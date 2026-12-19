# Chess-Gmm — Play Against Stockfish 17.1

![React](https://img.shields.io/badge/React-18-61DAFB?style=flat-square&logo=react)
![TypeScript](https://img.shields.io/badge/TypeScript-5.8-3178C6?style=flat-square&logo=typescript&logoColor=white)
![Stockfish](https://img.shields.io/badge/Engine-Stockfish%2017.1-506CF5?style=flat-square)
![Node.js](https://img.shields.io/badge/Backend-Express-339933?style=flat-square&logo=node.js&logoColor=white)

> A modern chess interface where you play the world's strongest chess engine — the **official Stockfish 17.1**, compiled from source and served through a small Express backend over the UCI protocol. No difficulty dial: Stockfish always plays at full strength.

*(Formerly `grandmaster-frontend` — renamed to Chess-Gmm. Integration notes live in [INTEGRATION.md](INTEGRATION.md).)*

## Features

- Full chess rules implementation with move validation via **chess.js**
- Real-time position **evaluation bar**
- Move history tracking and captured-pieces display
- Game reset / controls
- Responsive Tailwind CSS + shadcn/ui interface
- Fast replies — best moves calculated in under a second at depth 20

## How it works

1. The frontend manages game state with `chess.js`
2. On the engine's turn, the current FEN position is sent to the backend
3. The Express server (`server/stockfish-server.cjs`) talks to the Stockfish binary via UCI
4. Stockfish (4 threads, 256 MB hash, NNUE evaluation) returns the best move + evaluation
5. The board updates instantly

## Getting started

```bash
npm install
npm start          # runs backend + frontend together (concurrently)
```

Or run the pieces separately:

```bash
npm run server     # Stockfish Express server  -> http://localhost:3001
npm run dev        # Vite frontend             -> http://localhost:8080
```

The Stockfish 17.1 binary ships pre-compiled in `stockfish/src/stockfish` — nothing to build.

## API

| Method | Endpoint | Purpose |
| --- | --- | --- |
| `POST` | `/api/move` | `{ "fen": "..." }` → `{ "bestMove": "e2e4", "evaluation": 0.23 }` |
| `POST` | `/api/evaluate` | `{ "fen": "..." }` → `{ "evaluation": 0.5 }` |
| `GET` | `/api/health` | `{ "status": "ok", "engine": "Stockfish 17.1" }` |

## Project structure

```
Chess-Gmm/
├── src/
│   ├── components/          # ChessBoard, ChessGame, ChessPiece, GameControls,
│   │   │                    # MoveHistory, CapturedPieces, EvaluationBar + shadcn/ui
│   ├── hooks/useStockfish.ts
│   └── pages/Index.tsx
├── server/
│   └── stockfish-server.cjs # Express backend (UCI bridge)
├── stockfish/               # Official Stockfish 17.1 source + compiled binary
└── package.json
```

## Credits

- **[Stockfish](https://github.com/official-stockfish/Stockfish)** — the engine (GPLv3-licensed; the bundled binary/source follows its terms)
- **[chess.js](https://github.com/jhlywa/chess.js)** — rules and move validation
- **[shadcn/ui](https://ui.shadcn.com/)** — component primitives

---

Built by [Redoyanul Haque](https://github.com/red1-for-hek) — developer from Bangladesh.

**Suggested Topics:** `chess` `stockfish` `chess-engine` `uci` `react` `typescript` `express` `nodejs` `game`
