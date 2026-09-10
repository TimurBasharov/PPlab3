import tkinter as tk
from tkinter import ttk, messagebox
from game_logic import TicTacToeGame, InvalidMoveError, CellOccupiedError, GameOverError


class TicTacToeUI:
    """Пользовательский интерфейс игры"""

    def __init__(self, root):
        self.root = root
        self.game = TicTacToeGame()
        self.setup_ui()
        self.apply_theme()

    def setup_ui(self):
        """Настройка интерфейса"""
        self.root.title("Крестики-нолики")
        self.root.geometry("400x500")
        self.root.minsize(300, 400)

        # Меню
        self.setup_menu()

        # Основной фрейм
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        # Настройка растягивания
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(0, weight=1)
        main_frame.rowconfigure(1, weight=1)

        # Панель статуса
        self.status_var = tk.StringVar(value="Ход: X")
        status_label = ttk.Label(main_frame, textvariable=self.status_var, font=('Arial', 12, 'bold'))
        status_label.grid(row=0, column=0, pady=(0, 10))

        # Игровое поле
        self.setup_game_board(main_frame)

        # Панель управления
        self.setup_control_panel(main_frame)

    def setup_menu(self):
        """Создание меню"""
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)

        # Меню "Игра"
        game_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Игра", menu=game_menu)
        game_menu.add_command(label="Новая игра", command=self.new_game)
        game_menu.add_separator()
        game_menu.add_command(label="Выход", command=self.root.quit)

        # Меню "Настройки"
        settings_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Настройки", menu=settings_menu)

        size_menu = tk.Menu(settings_menu, tearoff=0)
        settings_menu.add_cascade(label="Размер окна", menu=size_menu)
        size_menu.add_command(label="Маленький (300x400)", command=lambda: self.resize_window(300, 400))
        size_menu.add_command(label="Средний (400x500)", command=lambda: self.resize_window(400, 500))
        size_menu.add_command(label="Большой (500x600)", command=lambda: self.resize_window(500, 600))

        theme_menu = tk.Menu(settings_menu, tearoff=0)
        settings_menu.add_cascade(label="Тема", menu=theme_menu)
        theme_menu.add_command(label="Светлая", command=lambda: self.apply_theme("light"))
        theme_menu.add_command(label="Темная", command=lambda: self.apply_theme("dark"))

    def setup_game_board(self, parent):
        """Создание игрового поля"""
        board_frame = ttk.Frame(parent)
        board_frame.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), pady=10)

        # Настройка растягивания для равномерного распределения кнопок
        for i in range(3):
            board_frame.columnconfigure(i, weight=1)
            board_frame.rowconfigure(i, weight=1)

        self.buttons = []
        for row in range(3):
            button_row = []
            for col in range(3):
                button = tk.Button(
                    board_frame,
                    text='',
                    font=('Arial', 20, 'bold'),
                    width=4,
                    height=2,
                    command=lambda r=row, c=col: self.on_button_click(r, c)
                )
                button.grid(row=row, column=col, sticky=(tk.W, tk.E, tk.N, tk.S), padx=2, pady=2)
                button_row.append(button)
            self.buttons.append(button_row)

    def setup_control_panel(self, parent):
        """Панель управления"""
        control_frame = ttk.Frame(parent)
        control_frame.grid(row=2, column=0, pady=10)

        ttk.Button(control_frame, text="Новая игра", command=self.new_game).pack(side=tk.LEFT, padx=5)
        ttk.Button(control_frame, text="Сброс", command=self.reset_game).pack(side=tk.LEFT, padx=5)

    def on_button_click(self, row, col):
        """Обработка клика по кнопке"""
        try:
            self.game.make_move(row, col)
            self.update_ui()
            if self.game.is_game_over():
                self.show_game_result()
        except (InvalidMoveError, CellOccupiedError, GameOverError) as e:
            messagebox.showwarning("Внимание", str(e))
        except Exception as e:
            messagebox.showerror("Ошибка", f"Произошла непредвиденная ошибка: {e}")

    def update_ui(self):
        """Обновление интерфейса"""
        # Обновление кнопок
        board = self.game.get_board()
        for row in range(3):
            for col in range(3):
                self.buttons[row][col].config(text=board[row][col])

        # Обновление статуса
        if self.game.is_game_over():
            winner = self.game.get_winner()
            if winner:
                self.status_var.set(f"Победил: {winner}!")
            else:
                self.status_var.set("Ничья!")
        else:
            self.status_var.set(f"Ход: {self.game.get_current_player()}")

    def show_game_result(self):
        """Показать результат игры"""
        winner = self.game.get_winner()
        if winner:
            messagebox.showinfo("Игра завершена", f"Победил {winner}!")
        else:
            messagebox.showinfo("Игра завершена", "Ничья!")

    def new_game(self):
        """Новая игра"""
        self.game.reset_game()
        self.update_ui()

    def reset_game(self):
        """Сброс игры"""
        self.game.reset_game()
        self.update_ui()
        messagebox.showinfo("Сброс", "Игра сброшена!")

    def resize_window(self, width, height):
        """Изменение размера окна"""
        self.root.geometry(f"{width}x{height}")

    def apply_theme(self, theme="light"):
        """Применение темы оформления"""
        if theme == "light":
            bg_color = "white"
            fg_color = "black"
            button_bg = "lightgray"
        else:
            bg_color = "#2b2b2b"
            fg_color = "white"
            button_bg = "#3c3c3c"

        self.root.configure(bg=bg_color)

        # Обновление стиля кнопок
        for row in self.buttons:
            for button in row:
                button.configure(bg=button_bg, fg=fg_color, activebackground=bg_color)
