# Tic-tac-toe implementation plan

## Goal and scope
Build a Windows 11-inspired Tkinter desktop game for a standard 3×3 board. Ship two local modes: PvP and PvE against an AI with easy and unbeatable Minimax difficulty. Defer online multiplayer, larger boards/Gomoku, sound, and custom themes.

## Proposed architecture
- `tic_tac_toe/game.py`: board state, legal moves, turn/first-player handling, win/draw detection, winner line, and terminal-state input lock.
- `tic_tac_toe/ai.py`: easy random legal move and hard Minimax move; pure functions over board state.
- `tic_tac_toe/app.py`: Tkinter UI, mode/difficulty/first-player selection, board buttons, turn status, highlighted winning cells, scoreboard, keyboard controls, and new/reset actions.
- `tests/`: standard-library `unittest` tests for game rules, AI, and UI integration where a display is available.

## Delivery steps
1. Add project instructions and this plan to a `feature/tic-tac-toe-core` worktree from `develop`.
2. Implement the game engine test-first: empty board, legal/illegal move, alternating turns, each winning line, draw, and no moves after game end.
3. Implement AI test-first: easy selects only an empty cell; Minimax finds immediate wins/blocks and never loses against legal play.
4. Build the Tkinter UI: 3×3 responsive board, PvP/PvE mode, easy/hard selector, X/O first player, turn/win/draw status, win-line highlight, session X/O/draw scores, new game, and reset scores.
5. Add keyboard input (numpad 1–9, arrows + Enter, R new game) and UI integration tests.
6. Document launch, controls, and tests in README. Run tests, compile checks, diff checks, and launch/smoke-test the GUI on Windows.
7. Commit and push feature branch, open PR targeting `develop` with GitHub CLI, then verify the PR and checks with `gh`.

## Branch / worktree
- Integration base: `develop`.
- Feature branch: `feature/tic-tac-toe-core`.
- Worktree: `C:\Project\tic-tac-toe\.worktrees\feature-tic-tac-toe-core`.
