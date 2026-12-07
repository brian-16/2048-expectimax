# game/board.py
import random

SIZE = 4

def new_board():
    """Return an empty 4x4 board as a tuple of tuples."""
    return tuple(tuple([0] * SIZE) for _ in range(SIZE))

def add_random_tile(board, rng=None):
    """Add a 2 (90%) or 4 (10%) to a random empty cell."""
    rng = rng or random
    empties = [(r, c) for r in range(SIZE) for c in range(SIZE) if board[r][c] == 0]
    if not empties:
        return board
    r, c = rng.choice(empties)
    board_list = [list(row) for row in board]
    board_list[r][c] = 2 if rng.random() < 0.9 else 4
    return tuple(tuple(row) for row in board_list)

def _compress(row):
    """Slide nonzero tiles left and merge once."""
    tiles = [t for t in row if t != 0]
    merged = []
    i = 0
    while i < len(tiles):
        if i + 1 < len(tiles) and tiles[i] == tiles[i + 1]:
            merged.append(tiles[i] * 2)
            i += 2
        else:
            merged.append(tiles[i])
            i += 1
    merged += [0] * (SIZE - len(merged))
    return tuple(merged)

def _transpose(board):
    return tuple(tuple(board[c][r] for c in range(SIZE)) for r in range(SIZE))

def _reverse_rows(board):
    return tuple(tuple(reversed(row)) for row in board)

def move_left(board):
    return tuple(_compress(row) for row in board)

def move_right(board):
    return _reverse_rows(move_left(_reverse_rows(board)))

def move_up(board):
    return _transpose(move_left(_transpose(board)))

def move_down(board):
    return _transpose(move_right(_transpose(board)))

MOVES = {
    'left': move_left,
    'right': move_right,
    'up': move_up,
    'down': move_down,
}

def legal_moves(board):
    """Return list of (move_name, resulting_board) for moves that change state."""
    result = []
    for name, fn in MOVES.items():
        new_b = fn(board)
        if new_b != board:
            result.append((name, new_b))
    return result

def is_game_over(board):
    if any(0 in row for row in board):
        return False
    return not any(fn(board) != board for fn in MOVES.values())

def max_tile(board):
    return max(max(row) for row in board)

def has_won(board):
    return max_tile(board) >= 2048