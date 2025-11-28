import tkinter as tk
from ui import TicTacToeUI


def main():
    """Главная функция"""
    try:
        root = tk.Tk()
        app = TicTacToeUI(root)

        # Обработка закрытия окна
        def on_closing():
            root.quit()
            root.destroy()

        root.protocol("WM_DELETE_WINDOW", on_closing)
        root.mainloop()

    except Exception as e:
        print(f"Критическая ошибка: {e}")
        input("Нажмите Enter для выхода...")


if __name__ == "__main__":
    main()