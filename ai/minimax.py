from dataclasses import dataclass
from game.logic import is_terminal, evaluate
from game.state import apply_move, legal_moves, State


@dataclass
class Stats:
    nodes: int = 0


def minimax(state: State, depth: int, max_player: int, stats: Stats) -> int:
    stats.nodes += 1

    if depth == 0 or is_terminal(state):
        return evaluate(state)

    if state.to_move == max_player:
        return max(
            minimax(apply_move(state, m), depth - 1, max_player, stats)
            for m in legal_moves(state)
        )
    else:
        return min(
            minimax(apply_move(state, m), depth - 1, max_player, stats)
            for m in legal_moves(state)
        )
