import random
from typing import Optional


WIN_LINES = (
    (0, 1, 2),
    (3, 4, 5),
    (6, 7, 8),
    (0, 3, 6),
    (1, 4, 7),
    (2, 5, 8),
    (0, 4, 8),
    (2, 4, 6),
)
PLAYERS = ("X", "O")


class Game:
    """Rule and state model for a standard 3x3 game."""

    def __init__(self, first_player: str = "X"):
        if first_player not in PLAYERS:
            raise ValueError("first_player must be X or O")
        self.first_player = first_player
        self.reset(first_player)

    def reset(self, first_player: Optional[str] = None) -> None:
        if first_player is not None:
            if first_player not in PLAYERS:
                raise ValueError("first_player must be X or O")
            self.first_player = first_player
        self.board: list[Optional[str]] = [None] * 9
        self.current_player = self.first_player
        self.winner: Optional[str] = None
        self.winning_line: Optional[tuple[int, int, int]] = None
        self.is_draw = False
        self.move_count = 0

    @property
    def is_over(self) -> bool:
        return self.winner is not None or self.is_draw

    @property
    def available_moves(self) -> list[int]:
        return [index for index, cell in enumerate(self.board) if cell is None]

    def make_move(self, index: int, player: Optional[str] = None) -> bool:
        """Apply a move if legal; return False for invalid or terminal moves."""
        if self.is_over or not isinstance(index, int) or index not in range(9):
            return False
        if self.board[index] is not None:
            return False
        mark = player or self.current_player
        if mark != self.current_player:
            return False
        self.board[index] = mark
        self.move_count += 1
        self.winning_line = self._find_winning_line(mark)
        if self.winning_line:
            self.winner = mark
        elif self.move_count == 9:
            self.is_draw = True
        else:
            self.current_player = "O" if mark == "X" else "X"
        return True

    def _find_winning_line(self, player: str) -> Optional[tuple[int, int, int]]:
        for line in WIN_LINES:
            if all(self.board[index] == player for index in line):
                return line
        return None

    @staticmethod
    def winner_for(board: list[Optional[str]]) -> Optional[str]:
        for line in WIN_LINES:
            mark = board[line[0]]
            if mark is not None and all(board[index] == mark for index in line):
                return mark
        return None


def minimax_move(board: list[Optional[str]], ai_player: str = "O") -> Optional[int]:
    """Find a forced win or draw with perfect play, choosing deterministically."""
    if ai_player not in PLAYERS:
        raise ValueError("ai_player must be X or O")
    if len(board) != 9:
        raise ValueError("board must contain exactly nine cells")
    if Game.winner_for(board) or all(cell is not None for cell in board):
        return None
    opponent = "O" if ai_player == "X" else "X"

    def score(state: list[Optional[str]], player: str, depth: int) -> int:
        winner = Game.winner_for(state)
        if winner == ai_player:
            return 10 - depth
        if winner == opponent:
            return depth - 10
        moves = [i for i, cell in enumerate(state) if cell is None]
        if not moves:
            return 0
        values = []
        next_player = opponent if player == ai_player else ai_player
        for move in moves:
            state[move] = player
            values.append(score(state, next_player, depth + 1))
            state[move] = None
        return max(values) if player == ai_player else min(values)

    best_move = None
    best_score = -100
    for move in range(9):
        if board[move] is None:
            board[move] = ai_player
            candidate = score(board, opponent, 1)
            board[move] = None
            if candidate > best_score:
                best_score = candidate
                best_move = move
    return best_move


def easy_move(board: list[Optional[str]], rng=None) -> Optional[int]:
    """Pick a random open square. An injectable RNG makes tests reproducible."""
    moves = [index for index, cell in enumerate(board) if cell is None]
    if not moves:
        return None
    chooser = rng or random
    return chooser.choice(moves)


def medium_move(board: list[Optional[str]], ai_player: str = "O", rng=None) -> Optional[int]:
    """Take a win or block an immediate loss; otherwise pick a random move."""
    if ai_player not in PLAYERS:
        raise ValueError("ai_player must be X or O")
    moves = [index for index, cell in enumerate(board) if cell is None]
    if not moves:
        return None
    opponent = "O" if ai_player == "X" else "X"
    for player in (ai_player, opponent):
        for move in moves:
            board[move] = player
            wins = Game.winner_for(board) == player
            board[move] = None
            if wins:
                return move
    chooser = rng or random
    return chooser.choice(moves)


__all__ = ["Game", "WIN_LINES", "PLAYERS", "minimax_move", "easy_move", "medium_move"]
