# Chess AI Auto-Player

A Python-based Chess AI that automatically plays chess by recognizing the board from your screen and using the Stockfish engine to calculate optimal moves.

## Overview

This project enables you to:
- **Capture & Recognize** the chess board from your screen in real-time
- **Get AI Suggestions** using Stockfish chess engine
- **Auto-Play** moves by simulating mouse clicks on the board
- **Play as White, Black, or Both** sides
- **Flexible Input Modes** for manual opponent moves or fully automated gameplay

## Features

### 🎮 Core Features
- **Screen Capture**: Automatically captures the chessboard from your display
- **Board Recognition**: Detects and maps the 8x8 chess grid with piece positions
- **Stockfish Integration**: Uses Stockfish engine to calculate the best moves with adjustable time limits
- **Automatic Move Execution**: Simulates mouse clicks to play moves on screen
- **Two Game Modes**:
  - **Auto-Player Mode**: Fully automated gameplay (autoplayer.py)
  - **Manual Input Mode**: AI plays while you input opponent moves (manual_input_mode.py)

### ⚙️ Technical Capabilities
- Random move generation (0.5% chance for variety)
- Configurable thinking time (0.2-2.1 seconds)
- Move analysis and evaluation
- Coordinate system conversion (UCI to screen positions)
- Support for any chess interface that displays a chessboard

## Project Structure

```
ChessAI/
├── README.md
├── requirements.txt
├── src/
│   ├── autoplayer.py              # Fully automated gameplay
│   ├── manual_input_mode.py        # AI plays with manual opponent input
│   ├── chess_engine.py             # Stockfish integration & move execution
│   ├── board_recognition.py        # Board detection from screen
│   └── recognition_templates/      # Template images for board detection
└── tests/
    ├── test_chess_engine.py
    ├── test_board_recognition.py
    ├── test_ai_training.py
    └── test_game_storage.py
```

## Prerequisites

- **Python 3.8+**
- **Stockfish Chess Engine** installed on your system
  - Download from: https://stockfishchess.org/download/
  - Default path expected: `C:/stockfish/stockfish.exe` (Windows)

## Installation

1. **Clone or download this repository**

2. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Install Stockfish:**
   - Download from https://stockfishchess.org/download/
   - Extract and note the installation path
   - Update the path in the Python files if different from `C:/stockfish/stockfish.exe`

## Usage

### Running Auto-Player Mode
```bash
python src/autoplayer.py
```
- Select which side to play: `White`, `Black`, or `Both`
- The AI will automatically play against itself or opponents

### Running Manual Input Mode
```bash
python src/manual_input_mode.py
```
- Select which side to play: `White`, `Black`, or `Both`
- AI plays its moves automatically
- Click and drag on the board to input your opponent's moves

## Requirements

See `requirements.txt`:
- `opencv-python` - Board and piece detection
- `python-chess` - Chess logic and move validation
- `stockfish` - Chess engine interface
- `Pillow` - Screen capture utilities
- `mouse` - Mouse control for move execution

## Configuration

### Screen Position
- The chessboard must be visible on the **right 60% of your screen** (detected by the board recognition algorithm)
- Ensure adequate lighting and contrast for piece detection

### Stockfish Path
Edit the engine path in `autoplayer.py` and `manual_input_mode.py`:
```python
engine = chess.engine.SimpleEngine.popen_uci("C:/stockfish/stockfish.exe")
```

### Move Timing
Adjust thinking time in `chess_engine.py`:
```python
time=rand.uniform(0.2, 2.1)  # Min and max seconds
```

## How It Works

1. **Board Recognition**: Captures a screenshot and uses computer vision to identify:
   - Chessboard boundaries
   - Individual squares (8x8 grid)
   - Square positions for mouse movement

2. **Move Calculation**: 
   - Current board state is sent to Stockfish
   - Engine analyzes position and returns best move
   - Small chance (0.5%) for random moves for variety

3. **Move Execution**:
   - Converts chess notation (e.g., "e2e4") to screen coordinates
   - Simulates mouse movement to source square
   - Simulates click and drag to destination square

## Testing

Run the test suite:
```bash
python -m pytest tests/
```

Available tests:
- `test_chess_engine.py` - Engine functionality
- `test_board_recognition.py` - Board detection accuracy
- `test_ai_training.py` - AI training and evaluation
- `test_game_storage.py` - Game data storage

## Troubleshooting

| Issue | Solution |
|-------|----------|
| Board not detected | Ensure board is on right side of screen; check lighting |
| Stockfish not found | Verify Stockfish installation path |
| Moves not executing | Check mouse control permissions; ensure board is active window |
| Incorrect square mapping | Recalibrate board detection in `board_recognition.py` |

## Future Improvements

- [ ] Support for different board themes and colors
- [ ] GUI interface for easier configuration
- [ ] Move history and game replay
- [ ] Performance optimization for real-time board updates
- [ ] Support for multiple monitor setups
- [ ] Chess engine options selection

## License

This project is provided as-is for educational and experimental purposes.

## Contributing

Contributions are welcome! Feel free to submit issues or pull requests to improve the project.