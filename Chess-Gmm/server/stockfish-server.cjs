const express = require('express');
const cors = require('cors');
const { spawn } = require('child_process');
const path = require('path');

const app = express();
const PORT = 3001;

// Enable CORS for all origins
app.use(cors({
  origin: '*',
  methods: ['GET', 'POST', 'OPTIONS'],
  allowedHeaders: ['Content-Type']
}));
app.use(express.json());

// Stockfish engine path
const STOCKFISH_PATH = path.join(__dirname, '..', 'stockfish', 'src', 'stockfish');

// Create a Stockfish engine instance
let stockfish = null;
let engineReady = false;

function initStockfish() {
  return new Promise((resolve) => {
    if (stockfish) {
      stockfish.kill();
    }
    
    engineReady = false;
    stockfish = spawn(STOCKFISH_PATH);
    
    const onInitData = (data) => {
      const output = data.toString();
      if (output.includes('readyok')) {
        engineReady = true;
        stockfish.stdout.removeListener('data', onInitData);
        console.log('Stockfish engine ready');
        resolve();
      }
    };
    
    stockfish.stdout.on('data', onInitData);
    
    stockfish.stdin.write('uci\n');
    stockfish.stdin.write('setoption name Threads value 2\n');
    stockfish.stdin.write('setoption name Hash value 128\n');
    stockfish.stdin.write('isready\n');
  });
}

// Initialize on startup
initStockfish().then(() => {
  console.log('Stockfish server running on port ' + PORT);
  const server = app.listen(PORT);
  
  server.on('error', (err) => {
    if (err.code === 'EADDRINUSE') {
      console.error(`Port ${PORT} is already in use. Please kill the existing process or use a different port.`);
      process.exit(1);
    } else {
      console.error('Server error:', err);
    }
  });
}).catch(err => {
  console.error('Failed to initialize Stockfish:', err);
  process.exit(1);
});

// Get best move from Stockfish
app.post('/api/move', async (req, res) => {
  const { fen } = req.body;
  
  if (!fen) {
    return res.status(400).json({ error: 'FEN position required' });
  }
  
  console.log('Received move request for FEN:', fen);
  
  if (!engineReady) {
    return res.status(503).json({ error: 'Engine not ready' });
  }
  
  try {
    let bestMove = '';
    let evaluation = 0;
    let dataBuffer = '';
    
    const movePromise = new Promise((resolve, reject) => {
      const timeout = setTimeout(() => {
        console.log('Timeout waiting for stockfish response');
        stockfish.stdout.removeListener('data', onData);
        reject(new Error('Stockfish timeout'));
      }, 10000);
      
      const onData = (data) => {
        dataBuffer += data.toString();
        const lines = dataBuffer.split('\n');
        
        // Keep the last incomplete line in buffer
        dataBuffer = lines.pop() || '';
        
        for (const line of lines) {
          console.log('Stockfish:', line);
          
          // Parse evaluation
          if (line.includes('score cp')) {
            const match = line.match(/score cp (-?\d+)/);
            if (match) {
              evaluation = parseInt(match[1]) / 100;
            }
          } else if (line.includes('score mate')) {
            const match = line.match(/score mate (-?\d+)/);
            if (match) {
              const mateIn = parseInt(match[1]);
              evaluation = mateIn > 0 ? 100 : -100;
            }
          }
          
          // Get best move
          if (line.startsWith('bestmove')) {
            const parts = line.split(' ');
            bestMove = parts[1];
            console.log('Got best move:', bestMove, 'eval:', evaluation);
            clearTimeout(timeout);
            stockfish.stdout.removeListener('data', onData);
            resolve();
            return;
          }
        }
      };
      
      stockfish.stdout.on('data', onData);
      
      // Send position and search command
      console.log('Sending position to stockfish');
      stockfish.stdin.write(`position fen ${fen}\n`);
      stockfish.stdin.write('go depth 18\n');
    });
    
    await movePromise;
    
    res.json({ bestMove, evaluation });
  } catch (error) {
    console.error('Stockfish error:', error);
    res.status(500).json({ error: 'Failed to get move from Stockfish' });
  }
});

// Get evaluation for current position
app.post('/api/evaluate', async (req, res) => {
  const { fen } = req.body;
  
  if (!fen) {
    return res.status(400).json({ error: 'FEN position required' });
  }
  
  try {
    let evaluation = 0;
    let dataBuffer = '';
    
    const evalPromise = new Promise((resolve, reject) => {
      const timeout = setTimeout(() => {
        stockfish.stdout.removeListener('data', onData);
        reject(new Error('Stockfish timeout'));
      }, 5000);
      
      const onData = (data) => {
        dataBuffer += data.toString();
        const lines = dataBuffer.split('\n');
        dataBuffer = lines.pop() || '';
        
        for (const line of lines) {
          if (line.includes('score cp')) {
            const match = line.match(/score cp (-?\d+)/);
            if (match) {
              evaluation = parseInt(match[1]) / 100;
            }
          } else if (line.includes('score mate')) {
            const match = line.match(/score mate (-?\d+)/);
            if (match) {
              const mateIn = parseInt(match[1]);
              evaluation = mateIn > 0 ? 100 : -100;
            }
          }
          
          if (line.startsWith('bestmove')) {
            clearTimeout(timeout);
            stockfish.stdout.removeListener('data', onData);
            resolve();
            return;
          }
        }
      };
      
      stockfish.stdout.on('data', onData);
      stockfish.stdin.write(`position fen ${fen}\n`);
      stockfish.stdin.write('go depth 12\n');
    });
    
    await evalPromise;
    
    res.json({ evaluation });
  } catch (error) {
    console.error('Stockfish evaluation error:', error);
    res.status(500).json({ error: 'Failed to evaluate position' });
  }
});

// Health check
app.get('/api/health', (req, res) => {
  res.json({ status: engineReady ? 'ok' : 'initializing', engine: 'Stockfish 17.1' });
});

// Cleanup on exit
process.on('exit', () => {
  if (stockfish) {
    stockfish.kill();
  }
});
