# Tic-Tac-Toe Game 🎮

A fun and interactive tic-tac-toe game available in both Python CLI and web versions. Perfect for two players to enjoy classic gameplay with modern interfaces.

## Features

- **Two Game Modes**: Play via command line or in a web browser
- **Two-Player Support**: Take turns playing as X and O
- **Win Detection**: Automatically detects wins in rows, columns, and diagonals
- **Draw Detection**: Recognizes when the game ends in a tie
- **Modern UI**: Web version features smooth animations and responsive design
- **Easy to Use**: Simple number-based cell selection (1-9)

## Game Versions

### Python CLI Version
A classic command-line interface for terminal enthusiasts.

**How to Play:**
```bash
python3 tictactoe.py
```

**Gameplay:**
- Players take turns entering numbers 1-9 to place their mark
- Cells are numbered left to right, top to bottom
- The game automatically detects wins and draws
- Option to play multiple rounds

### Web Version
A modern, browser-based implementation with visual polish.

**How to Play:**
```bash
# Option 1: Open directly in browser
# Simply open tictactoe.html in your web browser

# Option 2: Serve via HTTP server
python3 -m http.server 8000
# Then navigate to http://localhost:8000/tictactoe.html
```

**Features:**
- Click any empty cell to place your mark
- Visual feedback with color-coded players (X: blue, O: purple)
- Hover effects for better user experience
- Winning cells highlighted with pulsing animation
- Responsive design that works on different screen sizes
- New Game button to reset and play again

## Game Rules

1. The game is played on a 3×3 grid
2. Players take turns marking cells with their symbol (X or O)
3. The first player to get three of their marks in a row (horizontally, vertically, or diagonally) wins
4. If all cells are filled and no player has won, the game ends in a draw

## Screenshots

### CLI Version
```
Welcome to Tic-Tac-Toe!
Players take turns marking cells with X or O.
Cells are numbered 1-9, left to right, top to bottom.


 X | O | X 
---+---+---
 O | X | O 
---+---+---
   |   | X 


Player X wins! Congratulations!
```

### Web Version
The web version features a clean, modern interface with:
- Gradient background
- Card-style game board
- Smooth animations
- Color-coded player marks
- Interactive hover states

## Installation

No installation required! Simply download the files:

```bash
# Clone the repository
git clone https://github.com/nshrotriya/tictactoe-game.git
cd tictactoe-game

# Play Python version
python3 tictactoe.py

# Or open the web version in your browser
# tictactoe.html
```

## Requirements

### Python Version
- Python 3.x
- No external dependencies required

### Web Version
- Any modern web browser (Chrome, Firefox, Safari, Edge)
- No external dependencies required

## Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest new features
- Submit pull requests
- Improve documentation

## License

This project is open source and available for educational and recreational purposes.

## Author

Created with ❤️ for classic gaming fun.

## Acknowledgments

- Inspired by the classic tic-tac-toe game
- Built with Python and modern web technologies
- Designed for simplicity and enjoyment