from database.connection import create_tables
import tkinter as tk
from gui.main_window import MainWindow


def main():
    create_tables()
    root = tk.Tk()
    app = MainWindow(root)
    root.mainloop()


if __name__ == "__main__":
    main()
