import itertools
import random
import unittest

from tic_tac_toe.game import Game, easy_move, medium_move, minimax_move


class AiTests(unittest.TestCase):
    def test_easy_ai_chooses_an_empty_cell(self):
        board = ["X", None, "O", None, "X", None, "O", None, None]

        self.assertIn(easy_move(board, random.Random(7)), {1, 3, 5, 7, 8})

    def test_easy_ai_returns_none_when_board_is_full(self):
        self.assertIsNone(easy_move(["X", "O", "X", "X", "O", "O", "O", "X", "X"]))

    def test_medium_ai_takes_a_winning_move(self):
        board = ["O", "O", None, "X", "X", None, None, None, None]
        self.assertEqual(medium_move(board, "O", random.Random(1)), 2)

    def test_medium_ai_blocks_an_immediate_opponent_win(self):
        board = ["X", "X", None, "O", None, None, None, None, None]
        self.assertEqual(medium_move(board, "O", random.Random(1)), 2)

    def test_medium_ai_always_returns_a_legal_move(self):
        board = ["X", None, None, None, "O", None, None, None, None]
        before = list(board)
        self.assertIn(medium_move(board, "X", random.Random(5)), [i for i, cell in enumerate(board) if cell is None])
        self.assertEqual(board, before)

    def test_minimax_takes_immediate_win(self):
        board = ["O", "O", None, "X", "X", None, None, None, None]
        self.assertEqual(minimax_move(board, "O"), 2)

    def test_minimax_blocks_opponents_immediate_win(self):
        board = ["X", "X", None, "O", None, None, None, None, None]
        self.assertEqual(minimax_move(board, "O"), 2)

    def test_minimax_does_not_mutate_board(self):
        board = ["X", None, None, None, "O", None, None, None, None]
        before = list(board)
        minimax_move(board, "O")
        self.assertEqual(board, before)

    def test_minimax_never_loses_against_every_reachable_opponent_line(self):
        def play(board, turn):
            outcome = Game.winner_for(board)
            if outcome:
                return outcome
            if all(cell is not None for cell in board):
                return "draw"
            if turn == "X":
                results = []
                for move, cell in enumerate(board):
                    if cell is None:
                        next_board = board.copy()
                        next_board[move] = "X"
                        results.append(play(next_board, "O"))
                return "X" if "X" in results else ("draw" if "draw" in results else "O")
            move = minimax_move(board, "O")
            next_board = board.copy()
            next_board[move] = "O"
            return play(next_board, "X")

        self.assertNotEqual(play([None] * 9, "X"), "X")

    def test_minimax_returns_none_on_terminal_board(self):
        self.assertIsNone(minimax_move(["X", "X", "X", "O", "O", None, None, None, None], "O"))


if __name__ == "__main__":
    unittest.main()
