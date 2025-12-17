import customtkinter as ctk
from tkinter import messagebox
import random

# ---------------- GAME LOGIC ---------------- #

class TicTacToe:
    def __init__(self):
        self.board = [" " for _ in range(9)]
        self.human = "O"
        self.ai = "X"

    def available_moves(self):
        return [i for i, v in enumerate(self.board) if v == " "]

    def make_move(self, i, player):
        if self.board[i] == " ":
            self.board[i] = player
            return True
        return False

    def winner(self):
        combos = [
            (0,1,2),(3,4,5),(6,7,8),
            (0,3,6),(1,4,7),(2,5,8),
            (0,4,8),(2,4,6)
        ]
        for a,b,c in combos:
            if self.board[a] == self.board[b] == self.board[c] != " ":
                return self.board[a]
        return None

    def full(self):
        return " " not in self.board

    def minimax(self, is_max):
        win = self.winner()
        if win == self.ai: return 1
        if win == self.human: return -1
        if self.full(): return 0

        scores = []
        for move in self.available_moves():
            self.board[move] = self.ai if is_max else self.human
            scores.append(self.minimax(not is_max))
            self.board[move] = " "
        return max(scores) if is_max else min(scores)

    def best_move(self):
        best, move = -999, None
        for m in self.available_moves():
            self.board[m] = self.ai
            score = self.minimax(False)
            self.board[m] = " "
            if score > best:
                best, move = score, m
        return move


# ---------------- MODERN UI ---------------- #

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class ModernUI(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Tic Tac Toe")
        self.geometry("360x420")
        self.resizable(False, False)

        self.game = TicTacToe()
        self.buttons = []

        self.label = ctk.CTkLabel(self, text="Your turn (O)", font=("Segoe UI", 18))
        self.label.pack(pady=20)

        grid = ctk.CTkFrame(self)
        grid.pack()

        for i in range(9):
            btn = ctk.CTkButton(
                grid, text=" ", width=90, height=90,
                font=("Segoe UI", 32),
                command=lambda i=i: self.click(i)
            )
            btn.grid(row=i//3, column=i%3, padx=5, pady=5)
            self.buttons.append(btn)

        ctk.CTkButton(self, text="Restart", command=self.reset).pack(pady=20)

        if random.choice([True, False]):
            self.after(400, self.ai_turn)

    def click(self, i):
        if self.game.board[i] != " ":
            return
        self.play(i, self.game.human)
        if not self.end():
            self.after(400, self.ai_turn)

    def ai_turn(self):
        move = self.game.best_move()
        if move is not None:
            self.play(move, self.game.ai)
            self.end()

    def play(self, i, player):
        self.game.make_move(i, player)
        self.buttons[i].configure(text=player, state="disabled")

    def end(self):
        win = self.game.winner()
        if win:
            messagebox.showinfo("Game Over", f"{win} wins!")
            self.disable()
            return True
        if self.game.full():
            messagebox.showinfo("Game Over", "Draw!")
            return True
        return False

    def disable(self):
        for b in self.buttons:
            b.configure(state="disabled")

    def reset(self):
        self.game = TicTacToe()
        for b in self.buttons:
            b.configure(text=" ", state="normal")


if __name__ == "__main__":
    ModernUI().mainloop()
