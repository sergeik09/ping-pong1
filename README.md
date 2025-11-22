# Ping Pong Game

A classic Pong game implemented in Python using Pygame, featuring both single-player (against AI) and multiplayer modes.

## Features

- 🎮 Two game modes: Single Player (vs AI) and Multiplayer (2 players)
- 🏓 Classic Pong gameplay with score tracking
- 🖥️ Simple and clean interface
- ⚙️ Adjustable game settings (score limit, paddle speed, etc.)
- 🎨 Responsive design that works on different screen sizes

## Requirements

- Python 3.7+
- Pygame 2.5.2

## Installation

1. Clone the repository or download the source code
2. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

## How to Play

1. Run the game:
   ```
   python pong_game.py
   ```

2. In the main menu:
   - Press `1` for Single Player mode (play against AI)
   - Press `2` for Multiplayer mode (2 players on the same keyboard)
   - Press `Q` to quit the game

### Controls

#### Single Player:
- Player 1 (Left paddle): `W` (up) and `S` (down) keys
- AI controls the right paddle automatically

#### Multiplayer:
- Player 1 (Left paddle): `W` (up) and `S` (down) keys
- Player 2 (Right paddle): `↑` (up) and `↓` (down) arrow keys

#### Game Over:
- Press `R` to return to the main menu

## Game Rules

- The first player to score 5 points wins the game
- Each time the ball passes a player's paddle, the opponent scores a point
- The ball speeds up slightly with each hit
- The game ends when a player reaches the score limit

## Customization

You can modify the following constants in `pong_game.py` to customize the game:

- `WIDTH`, `HEIGHT`: Game window dimensions
- `PADDLE_WIDTH`, `PADDLE_HEIGHT`: Size of the paddles
- `BALL_SIZE`: Size of the ball
- `PADDLE_SPEED`: Movement speed of the paddles
- `BALL_SPEED_X`, `BALL_SPEED_Y`: Initial speed of the ball
- `FPS`: Frames per second (game speed)
- `SCORE_LIMIT`: Points needed to win the game

## License

This project is open source and available under the MIT License.
