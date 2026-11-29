# Tic-tac-toe

A Windows 11-inspired 3×3 desktop game written in Python and Tkinter.

## Features

- **PvP:** two people take turns locally.
- **PvE:** play as X or O against Easy (random legal move) or Hard (Minimax, cannot be beaten with perfect play).
- Choose who moves first, start a new game without losing session scores, or reset the X/O/draw scoreboard.
- Turn, win, and draw status; winning cells are highlighted.
- Keyboard: numeric keys 1–9 (including keypad where available) play a cell; arrow keys move the selection; Enter plays the selected cell; R starts a new game.

Online multiplayer, larger boards/Gomoku, sound effects, and custom themes are not in this version.

## Requirements

- Windows 11
- Python 3.10+ with Tkinter enabled
- No third-party packages required

## Run

From the repository root:

```powershell
python -m tic_tac_toe.app
```

## Tests

Uses Python's standard-library `unittest`:

```powershell
python -m unittest discover -s tests -v
```
