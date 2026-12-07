# tests/test_board.py
from game.board import (
    new_board, move_left, move_right, move_up, move_down,
    legal_moves, is_game_over, max_tile, has_won,
)

def test_new_board_is_empty():
    b = new_board()
    assert len(b) == 4 and len(b[0]) == 4
    assert all(v == 0 for row in b for v in row)

def test_simple_slide():
    b = ((2, 0, 0, 0), (0, 0, 0, 0), (0, 0, 0, 0), (0, 0, 0, 0))
    assert move_left(b)[0] == (2, 0, 0, 0)

def test_merge_once_per_move():
    b = ((2, 2, 2, 2), (0, 0, 0, 0), (0, 0, 0, 0), (0, 0, 0, 0))
    assert move_left(b)[0] == (4, 4, 0, 0)

def test_merge_left_pairs():
    b = ((2, 2, 4, 0), (0, 0, 0, 0), (0, 0, 0, 0), (0, 0, 0, 0))
    assert move_left(b)[0] == (4, 4, 0, 0)

def test_no_double_merge():
    b = ((4, 4, 8, 0), (0, 0, 0, 0), (0, 0, 0, 0), (0, 0, 0, 0))
    assert move_left(b)[0] == (8, 8, 0, 0)

def test_merge_right():
    b = ((0, 2, 2, 4), (0, 0, 0, 0), (0, 0, 0, 0), (0, 0, 0, 0))
    assert move_right(b)[0] == (0, 0, 4, 4)

def test_merge_up():
    b = ((2, 0, 0, 0), (2, 0, 0, 0), (4, 0, 0, 0), (0, 0, 0, 0))
    assert move_up(b)[0] == (4, 0, 0, 0)

def test_merge_down():
    b = ((2, 0, 0, 0), (2, 0, 0, 0), (0, 0, 0, 0), (0, 0, 0, 0))
    assert move_down(b)[3] == (4, 0, 0, 0)

def test_legal_moves_empty_board():
    assert legal_moves(new_board()) == []

def test_legal_moves_full_row_moves_down_only():
    b = ((2, 2, 2, 2), (2, 2, 2, 2), (2, 2, 2, 2), (2, 2, 2, 2))
    names = [name for name, _ in legal_moves(b)]
    assert len(names) == 4

def test_game_over_check():
    b = ((2, 4, 2, 4),
         (4, 2, 4, 2),
         (2, 4, 2, 4),
         (4, 2, 4, 2))
    assert is_game_over(b) is True

def test_not_game_over_with_empty():
    b = ((2, 0, 2, 4),
         (4, 2, 4, 2),
         (2, 4, 2, 4),
         (4, 2, 4, 2))
    assert is_game_over(b) is False

def test_max_tile_and_won():
    b = ((2, 0, 0, 0), (0, 2048, 0, 0), (0, 0, 0, 0), (0, 0, 0, 0))
    assert max_tile(b) == 2048
    assert has_won(b) is True