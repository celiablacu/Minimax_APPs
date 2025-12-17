import tkinter as tk
from tkinter import messagebox
import random


class TicTacToe:
    def __init__(self):
        self.board = [" " for _ in range(9)]
        self.human_player = "O"
        self.ai_player = "X"

    def available_moves(self):
        return [i for i, spot in enumerate(self.board) if spot == " "]

    def make_move(self, position, player):
        if self.board[position] == " ":
            self.board[position] = player
            return True
        return False

    def check_winner(self):
        win_conditions = [
            (0, 1, 2), (3, 4, 5), (6, 7, 8),
            (0, 3, 6), (1, 4, 7), (2, 5, 8),
            (0, 4, 8), (2, 4, 6)
        ]
        for a, b, c in win_conditions:
            if self.board[a] == self.board[b] == self.board[c] != " ":
                return self.board[a]
        return None

    def is_board_full(self):
        return " " not in self.board

    def minimax(self, is_maximizing):
        winner = self.check_winner()
        if winner == self.ai_player:
            return 1
        if winner == self.human_player:
            return -1
        if self.is_board_full():
            return 0

        if is_maximizing:
            best = -float("inf")
            for move in self.available_moves():
                self.board[move] = self.ai_player
                best = max(best, self.minimax(False))
                self.board[move] = " "
            return best
        else:
            best = float("inf")
            for move in self.available_moves():
                self.board[move] = self.human_player
                best = min(best, self.minimax(True))
                self.board[move] = " "
            return best

    def get_best_move(self):
        best_score = -float("inf")
        best_move = None
        for move in self.available_moves():
            self.board[move] = self.ai_player
            score = self.minimax(False)
            self.board[move] = " "
            if score > best_score:
                best_score = score
                best_move = move
        return best_move


class TicTacToeUI:
    def __init__(self):
        self.game = TicTacToe()
        self.root = tk.Tk()
        self.root.title("Tic Tac Toe")

        self.buttons = []
        self.status = tk.Label(self.root, text="Your turn (O)", font=("Arial", 14))
        self.status.grid(row=0, column=0, columnspan=3)

        for i in range(9):
            btn = tk.Button(
                self.root,
                text=" ",
                font=("Arial", 24),
                width=5,
                height=2,
                command=lambda i=i: self.on_click(i)
            )
            btn.grid(row=(i // 3) + 1, column=i % 3)
            self.buttons.append(btn)

        self.reset_btn = tk.Button(self.root, text="Restart", command=self.reset_game)
        self.reset_btn.grid(row=4, column=0, columnspan=3, sticky="we")

        self.ai_turn = random.choice([True, False])
        if self.ai_turn:
            self.root.after(500, self.ai_move)

    def on_click(self, index):
        if self.game.board[index] != " ":
            return

        self.make_ui_move(index, self.game.human_player)

        if self.check_game_end():
            return

        self.root.after(400, self.ai_move)

    def ai_move(self):
        move = self.game.get_best_move()
        if move is not None:
            self.make_ui_move(move, self.game.ai_player)
        self.check_game_end()

    def make_ui_move(self, index, player):
        self.game.make_move(index, player)
        self.buttons[index].config(text=player, state="disabled")

    def check_game_end(self):
        winner = self.game.check_winner()
        if winner:
            messagebox.showinfo("Game Over", f"{winner} wins!")
            self.disable_board()
            return True
        if self.game.is_board_full():
            messagebox.showinfo("Game Over", "It's a draw!")
            return True
        return False

    def disable_board(self):
        for btn in self.buttons:
            btn.config(state="disabled")

    def reset_game(self):
        self.game = TicTacToe()
        for btn in self.buttons:
            btn.config(text=" ", state="normal")

    def run(self):
        self.root.mainloop()


if __name__ == "__main__":
    TicTacToeUI().run()
