# agent/greedy.py
from game.board import legal_moves
from agent.heuristics import evaluate

def best_move(board):
    """One-move lookahead: pick the move that maximizes immediate heuristic."""
    moves = legal_moves(board)
    if not moves:
        return None
    return max(moves, key=lambda name_board: evaluate(name_board[1]))[0]