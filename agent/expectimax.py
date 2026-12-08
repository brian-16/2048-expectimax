# agent/expectimax.py
from game.board import legal_moves, SIZE
from agent.heuristics import evaluate
import random

CACHE = {}
CACHE_LIMIT = 500_000

def _spawn_outcomes(board):
    """
    Yield (probability, new_board) for each distinct tile spawn.
    Collapses identical outcomes from different empty cells.
    """
    empties = [(r, c) for r in range(SIZE) for c in range(SIZE) if board[r][c] == 0]
    n = len(empties)
    if n == 0:
        return
    p_per_cell = 1.0 / n
    for r, c in empties:
        for value, prob in ((2, 0.9), (4, 0.1)):
            b = [list(row) for row in board]
            b[r][c] = value
            yield p_per_cell * prob, tuple(tuple(row) for row in b)

def _max_node(board, depth):
    if depth == 0:
        return evaluate(board)
    moves = legal_moves(board)
    if not moves:
        return evaluate(board) - 10_000  # losing is bad
    return max(_chance_node(new_board, depth) for _, new_board in moves)

def _chance_node(board, depth):
    """Expected value over all possible random spawns after a move."""
    key = board
    if key in CACHE:
        return CACHE[key]
    if depth == 0:
        return evaluate(board)
    total = 0.0
    for prob, new_board in _spawn_outcomes(board):
        total += prob * _max_node(new_board, depth - 1)
    if len(CACHE) < CACHE_LIMIT:
        CACHE[key] = total
    return total

def best_move(board, depth=3, rng=None):
    """Choose the move with the highest expected value."""
    rng = rng or random
    moves = legal_moves(board)
    if not moves:
        return None
    scored = []
    for name, new_board in moves:
        val = _chance_node(new_board, depth)
        scored.append((val, name))
    scored.sort(reverse=True)
    return scored[0][1]

def clear_cache():
    CACHE.clear()