import unittest
from game_logic import TicTacToeGame, InvalidMoveError, CellOccupiedError, GameOverError


class TestTicTacToeGame(unittest.TestCase):
    def setUp(self):
        self.game = TicTacToeGame()

    def test_initial_state(self):
        """Тест начального состояния"""
        self.assertEqual(self.game.get_current_player(), 'X')
        self.assertFalse(self.game.is_game_over())
        self.assertIsNone(self.game.get_winner())

    def test_valid_move(self):
        """Тест корректного хода"""
        self.game.make_move(0, 0)
        board = self.game.get_board()
        self.assertEqual(board[0][0], 'X')
        self.assertEqual(self.game.get_current_player(), 'O')

    def test_invalid_move(self):
        """Тест некорректного хода"""
        with self.assertRaises(InvalidMoveError):
            self.game.make_move(3, 3)

    def test_cell_occupied(self):
        """Тест занятой ячейки"""
        self.game.make_move(0, 0)
        with self.assertRaises(CellOccupiedError):
            self.game.make_move(0, 0)

    def test_win_condition(self):
        """Тест условия победы"""
        # X побеждает по первой строке
        moves = [(0, 0), (1, 0), (0, 1), (1, 1), (0, 2)]
        for row, col in moves:
            self.game.make_move(row, col)
        self.assertTrue(self.game.is_game_over())
        self.assertEqual(self.game.get_winner(), 'X')

    def test_draw(self):
        """Тест ничьей"""
        moves = [
            (0, 0), (0, 1), (0, 2),
            (1, 1), (1, 0), (1, 2),
            (2, 1), (2, 0), (2, 2)
        ]
        for row, col in moves:
            self.game.make_move(row, col)
        self.assertTrue(self.game.is_game_over())
        self.assertIsNone(self.game.get_winner())


if __name__ == '__main__':
    unittest.main()
