# Blocks Collect Game

A simple arcade-style game built using Python and Pygame.

## Overview

Blocks Collect Game is a 2D arcade-style game where the player controls a character to collect items while avoiding bombs. The game includes scoring, increasing difficulty, and a game over system with restart options.

## Features

- Player movement using arrow keys
- Collectible items to increase score
- Bombs that end the game on collision
- Score tracking system
- Game Over screen with Play Again and Quit options
- Button hover animations and smooth UI effects

## Controls

- Left Arrow: Move left
- Right Arrow: Move right
- Mouse: Navigate buttons in Game Over screen

## How to Run

1. Install dependencies:
```
pip install pygame
```

2. Run the game:
```
python main.py
```

## Project Structure

- main.py: Entry point of the game
- game.py: Core game logic and state management
- player.py: Player movement and rendering
- entities.py: Item and Bomb objects
- settings.py: Game configuration values

## Future Improvements

- Sound effects for actions
- High score saving system
- Start menu screen
- Difficulty scaling system
- Power-ups and special items

## Requirements

- Python 3.x
- Pygame library

## Notes

This project is built for learning purposes and can be extended into a more advanced arcade game.
