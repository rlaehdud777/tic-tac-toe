# Tic-tac-toe project workflow

## Git Flow
- `main` is for release-ready code; do not develop directly on it.
- `develop` is the integration branch. Feature branches start from `develop` and merge by pull request.
- Use `feature/<short-description>`, `bugfix/<short-description>`, and `release/<version>` / `hotfix/<short-description>` names as appropriate.
- Keep each task in a durable worktree under `.worktrees/`, with one branch checked out per worktree. Do not work directly on shared `main` or `develop`.
- Create a named branch worktree from the repository root with `git worktree add .worktrees/<branch-slug> -b <branch-name> develop`, then run Hermes inside that worktree. Do not use disposable `hermes -w` for persistent feature branches.
- Push task branches and open PRs targeting `develop`. Use GitHub CLI (`gh`) for GitHub operations. Prefer dedicated `gh` commands and use `gh api` only when there is no suitable command. Never place tokens in remote URLs.
- Never force-push shared branches or discard uncommitted work when removing worktrees.

## App scope
- Build a Windows 11-inspired desktop Tic-tac-toe game in Python using Tkinter and the standard library.
- First release: standard 3x3 board; local PvP and PvE against AI with easy and unbeatable Minimax difficulty. Defer online play, larger boards/Gomoku, sound, and custom themes.
- Keep game rules and AI independent from UI, and test with Python's standard-library `unittest` when pytest is unavailable.
- Write behavior tests first and follow RED-GREEN-REFACTOR. Check the available Python/UI/test environment before choosing dependencies.

## Project status
- GitHub repository `rlaehdud777/tic-tac-toe` is public and initialized on `main`/`develop`.
- The active implementation branch is `feature/tic-tac-toe-core`; use its dedicated worktree under `.worktrees/` and target `develop` with a PR.
