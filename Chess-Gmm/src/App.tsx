import { useState, useEffect, useCallback } from 'react';
import { Chess, Square } from 'chess.js';
import './App.css';

const PIECES: Record<string, string> = {
  'wp': '♙', 'wr': '♖', 'wn': '♘', 'wb': '♗', 'wq': '♕', 'wk': '♔',
  'bp': '♟', 'br': '♜', 'bn': '♞', 'bb': '♝', 'bq': '♛', 'bk': '♚',
};

const API_URL = '/api';

function App() {
  const [game] = useState(() => new Chess());
  const [board, setBoard] = useState(game.board());
  const [selected, setSelected] = useState<Square | null>(null);
  const [validMoves, setValidMoves] = useState<Square[]>([]);
  const [status, setStatus] = useState('Your turn (White)');
  const [moves, setMoves] = useState<string[]>([]);
  const [isThinking, setIsThinking] = useState(false);
  const [engineReady, setEngineReady] = useState(false);

  // Check if engine is ready
  useEffect(() => {
    const checkEngine = async () => {
      try {
        const res = await fetch(`${API_URL}/health`);
        const data = await res.json();
        if (data.status === 'ok') {
          setEngineReady(true);
        } else {
          setTimeout(checkEngine, 1000);
        }
      } catch {
        setTimeout(checkEngine, 1000);
      }
    };
    checkEngine();
  }, []);

  const updateBoard = useCallback(() => {
    setBoard([...game.board()]);
    setMoves(game.history());
    
    if (game.isCheckmate()) {
      setStatus(game.turn() === 'w' ? 'Checkmate! Stockfish wins!' : 'Checkmate! You win!');
    } else if (game.isDraw()) {
      setStatus('Draw!');
    } else if (game.isCheck()) {
      setStatus(game.turn() === 'w' ? 'Check! Your turn' : 'Check! Stockfish thinking...');
    } else {
      setStatus(game.turn() === 'w' ? 'Your turn (White)' : 'Stockfish thinking...');
    }
  }, [game]);

  const makeStockfishMove = useCallback(async () => {
    if (game.isGameOver()) return;
    
    setIsThinking(true);
    try {
      const res = await fetch(`${API_URL}/move`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ fen: game.fen() })
      });
      
      const data = await res.json();
      
      if (data.bestMove) {
        const from = data.bestMove.slice(0, 2) as Square;
        const to = data.bestMove.slice(2, 4) as Square;
        const promotion = data.bestMove[4] as 'q' | 'r' | 'b' | 'n' | undefined;
        
        game.move({ from, to, promotion });
        updateBoard();
      }
    } catch (err) {
      console.error('Stockfish error:', err);
      setStatus('Error getting move from Stockfish');
    } finally {
      setIsThinking(false);
    }
  }, [game, updateBoard]);

  const handleSquareClick = useCallback((row: number, col: number) => {
    if (game.turn() !== 'w' || game.isGameOver() || isThinking) return;
    
    const files = 'abcdefgh';
    const square = `${files[col]}${8 - row}` as Square;
    const piece = game.get(square);
    
    if (selected) {
      // Try to make a move
      const move = validMoves.includes(square);
      
      if (move) {
        // Check for promotion
        const fromPiece = game.get(selected);
        const isPromotion = fromPiece?.type === 'p' && (row === 0 || row === 7);
        
        try {
          game.move({
            from: selected,
            to: square,
            promotion: isPromotion ? 'q' : undefined
          });
          updateBoard();
          setSelected(null);
          setValidMoves([]);
          
          // Stockfish's turn
          if (!game.isGameOver()) {
            setTimeout(makeStockfishMove, 300);
          }
        } catch {
          setSelected(null);
          setValidMoves([]);
        }
      } else if (piece && piece.color === 'w') {
        // Select new piece
        setSelected(square);
        const moves = game.moves({ square, verbose: true });
        setValidMoves(moves.map(m => m.to as Square));
      } else {
        setSelected(null);
        setValidMoves([]);
      }
    } else {
      // Select piece
      if (piece && piece.color === 'w') {
        setSelected(square);
        const moves = game.moves({ square, verbose: true });
        setValidMoves(moves.map(m => m.to as Square));
      }
    }
  }, [game, selected, validMoves, isThinking, updateBoard, makeStockfishMove]);

  const resetGame = () => {
    game.reset();
    setSelected(null);
    setValidMoves([]);
    updateBoard();
  };

  const getSquareColor = (row: number, col: number) => {
    const files = 'abcdefgh';
    const square = `${files[col]}${8 - row}` as Square;
    const isLight = (row + col) % 2 === 0;
    const isSelected = selected === square;
    const isValidMove = validMoves.includes(square);
    
    if (isSelected) return '#7b61ff';
    if (isValidMove) return isLight ? '#90EE90' : '#228B22';
    return isLight ? '#f0d9b5' : '#b58863';
  };

  return (
    <div className="app">
      <h1>♔ Chess vs Stockfish 17.1 ♚</h1>
      
      <div className="status-bar">
        {!engineReady ? (
          <span className="connecting">🔄 Connecting to Stockfish...</span>
        ) : isThinking ? (
          <span className="thinking">🤔 Stockfish is thinking...</span>
        ) : (
          <span>{status}</span>
        )}
      </div>

      <div className="game-container">
        <div className="board">
          {board.map((row, rowIdx) => (
            <div key={rowIdx} className="row">
              {row.map((square, colIdx) => {
                const piece = square;
                const pieceKey = piece ? `${piece.color}${piece.type}` : null;
                
                return (
                  <div
                    key={colIdx}
                    className="square"
                    style={{ backgroundColor: getSquareColor(rowIdx, colIdx) }}
                    onClick={() => handleSquareClick(rowIdx, colIdx)}
                  >
                    {pieceKey && (
                      <span className={`piece ${piece?.color === 'w' ? 'white' : 'black'}`}>
                        {PIECES[pieceKey]}
                      </span>
                    )}
                  </div>
                );
              })}
            </div>
          ))}
        </div>

        <div className="sidebar">
          <h3>Moves</h3>
          <div className="move-list">
            {moves.length === 0 ? (
              <p className="empty">No moves yet</p>
            ) : (
              moves.map((move, i) => (
                <span key={i} className="move">
                  {i % 2 === 0 && <strong>{Math.floor(i/2) + 1}.</strong>} {move}
                </span>
              ))
            )}
          </div>
          
          <button onClick={resetGame} className="reset-btn">
            🔄 New Game
          </button>
        </div>
      </div>
    </div>
  );
}

export default App;
