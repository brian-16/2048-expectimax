# agent/heuristics.py
from math import log2

SIZE = 4

# Weights to tune later
WEIGHTS = {
    'empties':      2.7,
    'smoothness':   -0.1,
    'monotonicity': 1.0,
    'max_corner':   1.0,
    'merge_potential': 0.5,
}

def _empty_count(board):
    return sum(1 for row in board for v in row if v == 0)

def _smoothness(board):
    """Penalize adjacent tiles with different values."""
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
    """Reward rows/cols sorted in one direction (helps keep tiles aligned)."""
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

def _corner_bonus(board):
    """Reward the max tile being in a corner."""
    m = max(max(row) for row in board)
    corners = [board[0][0], board[0][3], board[3][0], board[3][3]]
    return 1.0 if m in corners else 0.0

def _merge_potential(board):
    """Count adjacent equal pairs — they can merge later."""
    count = 0
    for r in range(SIZE):
        for c in range(SIZE):
            v = board[r][c]
            if v == 0: continue
            if c + 1 < SIZE and board[r][c + 1] == v: count += 1
            if r + 1 < SIZE and board[r + 1][c] == v: count += 1
    return count

def evaluate(board):
    """Higher = better board state."""
    return (
        WEIGHTS['empties']          * _empty_count(board) +
        WEIGHTS['smoothness']       * _smoothness(board) +
        WEIGHTS['monotonicity']     * _monotonicity(board) +
        WEIGHTS['max_corner']       * _corner_bonus(board) +
        WEIGHTS['merge_potential']  * _merge_potential(board)
    )