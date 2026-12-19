# ChessMaster - Play Against Stockfish 17.1

A modern chess game interface powered by the official **Stockfish 17.1** chess engine.

## Features

- ✨ Play against the world's strongest chess engine: **Stockfish 17.1**
- 🎯 Full chess rules implementation with move validation
- 📊 Real-time position evaluation
- 🎨 Beautiful, responsive UI with Tailwind CSS
- ⚡ Fast, instant moves from the engine
- 📝 Move history tracking
- 🎭 Captured pieces display
- 🔄 Game reset functionality

## Tech Stack

### Frontend
- **React** + **TypeScript**
- **Vite** for blazing fast development
- **chess.js** for move validation and game logic
- **Tailwind CSS** + **shadcn/ui** for styling

### Backend
- **Node.js** Express server
- **Official Stockfish 17.1** (compiled from source)
- UCI protocol communication

## Project Structure

```
grandmaster-frontend/
├── src/
│   ├── components/
│   │   ├── ChessBoard.tsx       # Chess board display
│   │   ├── ChessGame.tsx        # Main game logic
│   │   ├── ChessPiece.tsx       # Piece rendering
│   │   ├── GameControls.tsx     # Reset and game controls
│   │   ├── MoveHistory.tsx      # Move list display
│   │   ├── CapturedPieces.tsx   # Captured pieces display
│   │   ├── EvaluationBar.tsx    # Position evaluation bar
│   │   └── ui/                  # shadcn/ui components
│   ├── hooks/
│   │   └── useStockfish.ts      # Stockfish API integration
│   └── pages/
│       └── Index.tsx            # Main page
├── server/
│   └── stockfish-server.cjs     # Stockfish backend server
├── stockfish/                   # Official Stockfish 17.1 source
│   └── src/
│       └── stockfish           # Compiled binary
└── package.json
```

## Installation & Setup

### 1. Install Dependencies

```bash
npm install
```

### 2. Stockfish is Already Compiled

The Stockfish 17.1 engine has been compiled from the official repository and is located at:
```
stockfish/src/stockfish
```

### 3. Run the Application

Start both the backend server and frontend:

```bash
npm start
```

Or run them separately:

```bash
# Terminal 1 - Backend (Stockfish server)
npm run server

# Terminal 2 - Frontend
npm run dev
```

The app will be available at:
- Frontend: http://localhost:8080
- Backend API: http://localhost:3001

## How It Works

1. **Frontend** (`ChessGame.tsx`) manages the game state using `chess.js`
2. When it's the engine's turn, the frontend sends the current FEN position to the backend
3. **Backend** (`stockfish-server.cjs`) communicates with the Stockfish binary via UCI protocol
4. Stockfish calculates the best move (depth 20) and returns it with an evaluation
5. Frontend applies the move and updates the board

## API Endpoints

### POST `/api/move`
Get the best move for a position
```json
Request: { "fen": "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1" }
Response: { "bestMove": "e2e4", "evaluation": 0.23 }
```

### POST `/api/evaluate`
Get evaluation for a position
```json
Request: { "fen": "..." }
Response: { "evaluation": 0.5 }
```

### GET `/api/health`
Check if the server is running
```json
Response: { "status": "ok", "engine": "Stockfish 17.1" }
```

## Stockfish Configuration

The engine is configured with:
- **4 threads** for parallel search
- **256 MB** hash table
- **Depth 20** for move calculation
- **NNUE** (Neural Network) evaluation enabled

## Development

```bash
# Run frontend only
npm run dev

# Run backend only
npm run server

# Build for production
npm run build

# Preview production build
npm run preview
```

## What Was Changed

1. ✅ Removed `stockfish.js` (browser-based, weaker version)
2. ✅ Integrated official **Stockfish 17.1** (native, strongest version)
3. ✅ Created Express backend server to communicate with Stockfish via UCI
4. ✅ Removed bot difficulty options (Stockfish always plays at maximum strength)
5. ✅ Removed GameStats component (no difficulty selection needed)
6. ✅ Simplified UI to focus on the game
7. ✅ Instant, powerful moves from the real Stockfish engine

## Performance

- Stockfish calculates moves in **<1 second** at depth 20
- Evaluation runs at depth 15 for real-time position assessment
- Multi-threaded search utilizes 4 CPU cores

## Credits

- **Stockfish**: https://github.com/official-stockfish/Stockfish
- **chess.js**: https://github.com/jhlywa/chess.js
- **shadcn/ui**: https://ui.shadcn.com/

---

Enjoy playing against one of the strongest chess engines in the world! 🏆♟️
