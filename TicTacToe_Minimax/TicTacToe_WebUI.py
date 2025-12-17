from flask import Flask, render_template, request, jsonify
import copy

app = Flask(__name__)

class TicTacToe:
    def __init__(self, board=None):
        self.board = board or [" "] * 9
        self.human = "O"
        self.ai = "X"

    def available(self):
        return [i for i, v in enumerate(self.board) if v == " "]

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
        for m in self.available():
            self.board[m] = self.ai if is_max else self.human
            scores.append(self.minimax(not is_max))
            self.board[m] = " "
        return max(scores) if is_max else min(scores)

    def best(self):
        best, move = -999, None
        for m in self.available():
            self.board[m] = self.ai
            score = self.minimax(False)
            self.board[m] = " "
            if score > best:
                best, move = score, m
        return move


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/move", methods=["POST"])
def move():
    data = request.json
    game = TicTacToe(data["board"])
    game.board[data["pos"]] = game.human

    if game.winner() or game.full():
        return jsonify(game.board)

    ai = game.best()
    if ai is not None:
        game.board[ai] = game.ai

    return jsonify(game.board)


if __name__ == "__main__":
    app.run(debug=True)
