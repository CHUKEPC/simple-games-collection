import tkinter as tk
from tkinter import messagebox
import math

class TicTacToe:
    def __init__(self):
        self.window = tk.Tk()
        self.window.title("Крестики-нолики")

        self.board = [""] * 9
        self.buttons = []
        self.game_mode = None  # 'pvp' или 'pve'
        self.current_player = "X"

        self.show_menu()

    def show_menu(self):
        """Создает начальный экран выбора режима"""
        self.menu_frame = tk.Frame(self.window)
        self.menu_frame.pack(padx=20, pady=20)

        tk.Label(self.menu_frame, text="Выберите режим игры:", font=("Arial", 14)).pack(pady=10)

        tk.Button(self.menu_frame, text="Друг против друга", font=("Arial", 12), width=20,
                  command=lambda: self.start_game("pvp")).pack(pady=5)

        tk.Button(self.menu_frame, text="Против умного бота", font=("Arial", 12), width=20,
                  command=lambda: self.start_game("pve")).pack(pady=5)

    def start_game(self, mode):
        """Очищает меню и запускает игровое поле"""
        self.game_mode = mode
        self.menu_frame.destroy()

        self.game_frame = tk.Frame(self.window)
        self.game_frame.pack()

        for i in range(9):
            btn = tk.Button(self.game_frame, text="", font=("Arial", 24), width=5, height=2,
                            command=lambda i=i: self.handle_click(i))
            btn.grid(row=i//3, column=i%3)
            self.buttons.append(btn)

    def handle_click(self, index):
        if self.board[index] == "" and not self.check_winner_val("X") and not self.check_winner_val("O"):
            self.make_move(index, self.current_player)

            if self.is_game_over():
                return

            if self.game_mode == "pvp":
                # Переключаем игрока в режиме PvP
                self.current_player = "O" if self.current_player == "X" else "X"
            else:
                # Ход бота в режиме PvE
                self.current_player = "O"
                self.window.after(300, self.bot_move)

    def bot_move(self):
        best_score = -math.inf
        move = None
        for i in range(9):
            if self.board[i] == "":
                self.board[i] = "O"
                score = self.minimax(self.board, 0, False)
                self.board[i] = ""
                if score > best_score:
                    best_score = score
                    move = i

        if move is not None:
            self.make_move(move, "O")
            if not self.is_game_over():
                self.current_player = "X"

    def minimax(self, board, depth, is_maximizing):
        if self.check_winner_val("O"): return 10 - depth
        if self.check_winner_val("X"): return depth - 10
        if "" not in board: return 0

        if is_maximizing:
            best_score = -math.inf
            for i in range(9):
                if board[i] == "":
                    board[i] = "O"
                    score = self.minimax(board, depth + 1, False)
                    board[i] = ""
                    best_score = max(score, best_score)
            return best_score
        else:
            best_score = math.inf
            for i in range(9):
                if board[i] == "":
                    board[i] = "X"
                    score = self.minimax(board, depth + 1, True)
                    board[i] = ""
                    best_score = min(score, best_score)
            return best_score

    def make_move(self, index, player):
        self.board[index] = player
        self.buttons[index].config(text=player, state="disabled", disabledforeground="black")

    def check_winner_val(self, p):
        win_coords = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]
        return any(self.board[a] == self.board[b] == self.board[c] == p for a, b, c in win_coords)

    def is_game_over(self):
        winner = None
        if self.check_winner_val("X"): winner = "X"
        elif self.check_winner_val("O"): winner = "O"

        if winner:
            messagebox.showinfo("Конец игры", f"Победил игрок {winner}!")
            self.restart_app()
            return True
        elif "" not in self.board:
            messagebox.showinfo("Конец игры", "Ничья!")
            self.restart_app()
            return True
        return False

    def restart_app(self):
        """Возврат в главное меню"""
        self.game_frame.destroy()
        self.board = [""] * 9
        self.buttons = []
        self.current_player = "X"
        self.show_menu()

    def run(self):
        self.window.mainloop()

if __name__ == "__main__":
    TicTacToe().run()