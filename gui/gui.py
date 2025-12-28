import tkinter as tk
from tkinter import messagebox

from game.state import (
    initial_state, apply_move, legal_moves,
    EMPTY, MAX_PLAYER, MIN_PLAYER
)
from game.logic import is_terminal, winner
from ai.alphabeta import alphabeta, Stats
from benchmark.benchmark import run_benchmark


class TicTacToeGUI:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Tic-Tac-Toe | Alpha-Beta")

        self.state = initial_state()
        self.buttons = []

        self._create_board()

    def _create_board(self):
        for i in range(9):
            btn = tk.Button(
                self.root, text=" ", font=("Arial", 24),
                width=4, height=2,
                command=lambda i=i: self._human_move(i)
            )
            btn.grid(row=i // 3, column=i % 3)
            self.buttons.append(btn)

    def _human_move(self, i):
        if self.state.board[i] != EMPTY or is_terminal(self.state):
            return

        self.state = apply_move(self.state, i)
        self._update_board()

        if not is_terminal(self.state):
            self._ai_move()

    def _ai_move(self):
        stats = Stats()
        best_val = 999
        best_move = None

        for m in legal_moves(self.state):
            val = alphabeta(
                apply_move(self.state, m),
                depth=9,
                alpha=-999,
                beta=999,
                max_player=MAX_PLAYER,
                stats=stats
            )
            if val < best_val:
                best_val = val
                best_move = m

        self.state = apply_move(self.state, best_move)
        self._update_board()

    def _update_board(self):
        symbols = {MAX_PLAYER: "X", MIN_PLAYER: "O", EMPTY: " "}
        for i, v in enumerate(self.state.board):
            self.buttons[i]["text"] = symbols[v]

        if is_terminal(self.state):
            self._end_game()

    def _end_game(self):
        w = winner(self.state)
        if w == MAX_PLAYER:
            messagebox.showinfo("Oyun Bitti", "Kazandın!")
        elif w == MIN_PLAYER:
            messagebox.showinfo("Oyun Bitti", "AI kazandı!")
        else:
            messagebox.showinfo("Oyun Bitti", "Berabere!")

        run_benchmark()

    def run(self):
        self.root.mainloop()
