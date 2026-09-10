class TicTacToeError(Exception):
    """Базовое исключение для игры"""
    pass


class InvalidMoveError(TicTacToeError):
    """Некорректный ход"""
    pass


class CellOccupiedError(TicTacToeError):
    """Ячейка уже занята"""
    pass


class GameOverError(TicTacToeError):
    """Игра завершена"""
    pass


class TicTacToeGame:
    """Логика игры в крестики-нолики"""

    def __init__(self):
        self.reset_game()

    def reset_game(self):
        """Сброс игры"""
        self.board = [['' for _ in range(3)] for _ in range(3)]
        self.current_player = 'X'
        self.game_over = False
        self.winner = None

    def make_move(self, row, col):
        """
        Выполнение хода

        Args:
            row (int): Строка (0-2)
            col (int): Столбец (0-2)

        Raises:
            InvalidMoveError: Некорректные координаты
            CellOccupiedError: Ячейка занята
            GameOverError: Игра завершена
        """
        if self.game_over:
            raise GameOverError("Игра завершена")
        if not (0 <= row <= 2 and 0 <= col <= 2):
            raise InvalidMoveError("Некорректные координаты")
        if self.board[row][col] != '':
            raise CellOccupiedError("Ячейка уже занята")

        self.board[row][col] = self.current_player

        if self.check_winner():
            self.winner = self.current_player
            self.game_over = True
        elif self.is_board_full():
            self.game_over = True
        else:
            self.current_player = 'O' if self.current_player == 'X' else 'X'

    def check_winner(self):
        """Проверка победы"""
        # Проверка строк
        for row in self.board:
            if row[0] == row[1] == row[2] != '':
                return True
        # Проверка столбцов
        for col in range(3):
            if self.board[0][col] == self.board[1][col] == self.board[2][col] != '':
                return True
        # Проверка диагоналей
        if self.board[0][0] == self.board[1][1] == self.board[2][2] != '':
            return True
        if self.board[0][2] == self.board[1][1] == self.board[2][0] != '':
            return True
        return False

    def is_board_full(self):
        """Проверка заполненности поля"""
        for row in self.board:
            for cell in row:
                if cell == '':
                    return False
        return True

    def get_board(self):
        """Получить текущее состояние доски"""
        return self.board

    def get_current_player(self):
        """Получить текущего игрока"""
        return self.current_player

    def is_game_over(self):
        """Проверка завершения игры"""
        return self.game_over

    def get_winner(self):
        """Получить победителя"""
        return self.winner
