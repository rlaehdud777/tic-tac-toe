import unittest

from tic_tac_toe.game import Game, WIN_LINES


class GameTests(unittest.TestCase):
    def test_empty_board_starts_with_x(self):
        game = Game()
        self.assertEqual(game.board, [None] * 9)
        self.assertEqual(game.current_player, "X")
        self.assertIsNone(game.winner)

    def test_move_places_mark_and_switches_turn(self):
        game = Game()
        self.assertTrue(game.make_move(4))
        self.assertEqual(game.board[4], "X")
        self.assertEqual(game.current_player, "O")

    def test_occupied_cell_rejects_second_move(self):
        game = Game()
        game.make_move(0)
        self.assertFalse(game.make_move(0))
        self.assertEqual(game.board[0], "X")
        self.assertEqual(game.move_count, 1)

    def test_out_of_range_move_is_rejected(self):
        game = Game()
        self.assertFalse(game.make_move(9))
        self.assertFalse(game.make_move(-1))

    def test_every_winning_line_is_detected(self):
        for line in WIN_LINES:
            with self.subTest(line=line):
                game = Game()
                used = set(line)
                opponent_moves = [index for index in range(9) if index not in used]
                for move_number, index in enumerate(line):
                    self.assertTrue(game.make_move(index))
                    if move_number < 2:
                        self.assertTrue(game.make_move(opponent_moves[move_number]))
                self.assertEqual(game.winner, "X")
                self.assertEqual(game.winning_line, line)
                self.assertTrue(game.is_over)

    def test_draw_is_detected_and_blocks_further_moves(self):
        game = Game()
        for index in (0, 1, 2, 4, 3, 5, 7, 6, 8):
            self.assertTrue(game.make_move(index))
        self.assertTrue(game.is_draw)
        self.assertIsNone(game.winner)
        self.assertTrue(game.is_over)
        self.assertFalse(game.make_move(0))
        self.assertEqual(game.move_count, 9)

    def test_terminal_win_blocks_additional_moves(self):
        game = Game()
        for index in (0, 3, 1, 4, 2):
            game.make_move(index)
        self.assertFalse(game.make_move(5))
        self.assertEqual(game.winner, "X")

    def test_first_player_can_be_o_and_reset(self):
        game = Game("O")
        self.assertEqual(game.current_player, "O")
        game.make_move(0)
        game.reset("X")
        self.assertEqual(game.current_player, "X")
        self.assertEqual(game.board, [None] * 9)
        self.assertEqual(game.move_count, 0)


if __name__ == "__main__":
    unittest.main()
