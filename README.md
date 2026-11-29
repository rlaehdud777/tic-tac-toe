# Tic-tac-toe

Python desktop Tic-tac-toe game for Windows 11: standard 3×3 board, local two-player mode and single-player AI mode.

## Scope

- PvP local play and PvE vs computer (easy and unbeatable Minimax difficulty).
- X/O first-player choice, turn display, win-line highlight, draw detection, new game and session scoreboard.
- Numeric keypad 1–9 or arrow keys + Enter to select a square; R starts a new game.
- Online multiplayer, non-3×3 variants/Gomoku, sound and custom themes are out of scope for the first version.

## Run

```powershell
python -m tic_tac_toe.app
```

## Test

```powershell
python -m unittest discover -s tests -v
```
