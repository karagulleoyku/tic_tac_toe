from dataclasses import dataclass
from game.logic import is_terminal, evaluate
from game.state import apply_move, legal_moves, State


@dataclass
class Stats:
    nodes: int = 0


def alphabeta(state: State, depth: int, alpha: int, beta: int,
              max_player: int, stats: Stats) -> int:
    stats.nodes += 1

    if depth == 0 or is_terminal(state):
        return evaluate(state)

    if state.to_move == max_player:
        for m in legal_moves(state):
            alpha = max(
                alpha,
                alphabeta(apply_move(state, m), depth - 1,
                          alpha, beta, max_player, stats)
            )
            if alpha >= beta:
                break
        return alpha
    else:
        for m in legal_moves(state):
            beta = min(
                beta,
                alphabeta(apply_move(state, m), depth - 1,
                          alpha, beta, max_player, stats)
            )
            if alpha >= beta:
                break
        return beta
