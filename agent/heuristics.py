# agent/heuristics.py
from math import log2

SIZE = 4

WEIGHTS = {
    'empties':      2.7,
    'monotonicity': 1.0,
    'smoothness':   0.1,
    'max_tile':     1.0,
    'snake':        1.0,
}

# Standard 2048 snake matrix — rewards big tiles in top-left, snakes around
SNAKE_MATRIX = (
    (15, 14, 13, 12),
    ( 8,  9, 10, 11),
    ( 7,  6,  5,  4),
    ( 0,  1,  2,  3),
)


def _empty_count(board):
    return sum(1 for row in board for v in row if v == 0)


def _smoothness(board):
    """Reward adjacent tiles with similar values."""
    s = 0
    for r in range(SIZE):
        for c in range(SIZE):
            if board[r][c] == 0:
                continue
            v = log2(board[r][c])
            for dr, dc in ((0, 1), (1, 0)):
                nr, nc = r + dr, c + dc
                if nr < SIZE and nc < SIZE and board[nr][nc] != 0:
                    s -= abs(v - log2(board[nr][nc]))
    return s


def _monotonicity(board):
    """Sum of decreases along each row and column (snake-friendly)."""
    totals = [0, 0, 0, 0]
    for r in range(SIZE):
        for c in range(SIZE - 1):
            a, b = board[r][c], board[r][c + 1]
            if a and b:
                if a > b: totals[0] += log2(a) - log2(b)
                else:     totals[1] += log2(b) - log2(a)
    for c in range(SIZE):
        for r in range(SIZE - 1):
            a, b = board[r][c], board[r + 1][c]
            if a and b:
                if a > b: totals[2] += log2(a) - log2(b)
                else:     totals[3] += log2(b) - log2(a)
    return max(totals[0], totals[1]) + max(totals[2], totals[3])


def _max_tile_log(board):
    """log2 of the max tile — higher is better."""
    return log2(max(max(row) for row in board))


def _snake_score(board):
    """Weighted sum using the snake matrix. Rewards snake-shaped layouts."""
    return sum(
        SNAKE_MATRIX[r][c] * board[r][c]
        for r in range(SIZE) for c in range(SIZE)
    )


def evaluate(board):
    """Higher = better board state."""
    return (
        WEIGHTS['empties']      * _empty_count(board) +
        WEIGHTS['monotonicity'] * _monotonicity(board) +
        WEIGHTS['smoothness']   * _smoothness(board) +
        WEIGHTS['max_tile']     * _max_tile_log(board) +
        WEIGHTS['snake']        * _snake_score(board)
    )