import tkinter as tk
import unittest

from tic_tac_toe.app import TicTacToeApp


class AppIntegrationTests(unittest.TestCase):
    def setUp(self):
        self.root = tk.Tk()
        self.app = TicTacToeApp(self.root, schedule_ai=False)

    def tearDown(self):
        self.root.destroy()

    def test_pvp_button_flow_marks_winner_and_updates_score(self):
        self.app.mode_var.set("PvP")
        self.app._on_mode_change()
        for index in (0, 3, 1, 4, 2):
            self.app.play_cell(index)

        self.assertEqual(self.app.game.winner, "X")
        self.assertEqual(self.app.scores["X"], 1)
        self.assertEqual(self.app.status_var.get(), "X wins!")
        for index in self.app.game.winning_line:
            self.assertEqual(self.app.cells[index]["bg"], self.app.WIN_COLOR)
        self.assertFalse(self.app.play_cell(5))

    def test_new_game_resets_board_but_keeps_score(self):
        self.app.mode_var.set("PvP")
        self.app._on_mode_change()
        for index in (0, 3, 1, 4, 2):
            self.app.play_cell(index)
        self.app.new_game()

        self.assertEqual(self.app.game.board, [None] * 9)
        self.assertEqual(self.app.scores["X"], 1)

    def test_reset_scores_clears_session_totals(self):
        self.app.scores["X"] = 2
        self.app.scores["draws"] = 1
        self.app.reset_scores()

        self.assertEqual(self.app.scores, {"X": 0, "O": 0, "draws": 0})

    def test_pve_hard_ai_takes_winning_move(self):
        self.app.mode_var.set("PvE")
        self.app.ai_difficulty_var.set("Hard")
        self.app.new_game()
        self.app.game.board = ["O", "O", None, "X", "X", None, None, None, None]
        self.app.game.current_player = "O"
        self.app.play_ai_turn()

        self.assertEqual(self.app.game.winner, "O")
        self.assertEqual(self.app.game.board[2], "O")
        self.assertEqual(self.app.scores["O"], 1)

    def test_arrow_keys_move_selection_and_enter_plays(self):
        self.app.mode_var.set("PvP")
        self.app._on_mode_change()
        start = self.app.selected_index
        self.app.on_arrow("Right")
        self.assertEqual(self.app.selected_index, (start // 3) * 3 + ((start % 3 + 1) % 3))
        self.app.on_enter()

        selected = self.app.selected_index
        self.assertEqual(self.app.game.board[selected], "X")
        self.assertEqual(self.app.game.current_player, "O")


if __name__ == "__main__":
    unittest.main()
