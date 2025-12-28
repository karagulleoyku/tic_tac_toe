from dataclasses import dataclass
from typing import Tuple, List

EMPTY = 0
MAX_PLAYER = +1
MIN_PLAYER = -1


@dataclass(frozen=True)
class State:
    board: Tuple[int, ...]
    to_move: int


def initial_state() -> State:
    return State((EMPTY,) * 9, MAX_PLAYER)


def legal_moves(state: State) -> List[int]:
    return [i for i, v in enumerate(state.board) if v == EMPTY]


def apply_move(state: State, move: int) -> State:
    board = list(state.board)
    board[move] = state.to_move
    return State(tuple(board), -state.to_move)
