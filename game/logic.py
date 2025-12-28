from .state import State, EMPTY, MAX_PLAYER, MIN_PLAYER

WINNING_LINES = [
    (0,1,2),(3,4,5),(6,7,8),
    (0,3,6),(1,4,7),(2,5,8),
    (0,4,8),(2,4,6)
]


def winner(state: State) -> int:
    for a, b, c in WINNING_LINES:
        s = state.board[a] + state.board[b] + state.board[c]
        if s == 3:
            return MAX_PLAYER
        if s == -3:
            return MIN_PLAYER
    return 0


def is_terminal(state: State) -> bool:
    return winner(state) != 0 or all(c != EMPTY for c in state.board)


def evaluate(state: State) -> int:
    return winner(state)
