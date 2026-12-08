import time
import argparse
from game.board import (new_board, add_random_tile, legal_moves,
                        is_game_over, max_tile, MOVES)
from agent.expectimax import best_move as expectimax_move, clear_cache
from agent import greedy
from ui.terminal_ui import render

def play(agent='expectimax', depth=3, verbose=False):
    board = add_random_tile(add_random_tile(new_board()))
    moves = 0
    first_turn = True
    
    while not is_game_over(board):
        if verbose:
            # Pass first_turn so it only clears the screen once
            render(board, score=max_tile(board), moves=moves, first_render=first_turn)
            first_turn = False
            time.sleep(0.15) 
        
        if agent == 'expectimax':
            choice = expectimax_move(board, depth)
        else:
            choice = greedy.best_move(board)
            
        if choice is None:
            break
            
        board = MOVES[choice](board)
        board = add_random_tile(board)
        moves += 1
        
    if verbose:
        render(board, score=max_tile(board), moves=moves, first_render=False)
        print(f"\nGame Over! Final Score (Max Tile): {max_tile(board)}")
        
    return max_tile(board), moves

if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--agent', choices=['expectimax', 'greedy'], default='expectimax')
    p.add_argument('--depth', type=int, default=3)
    p.add_argument('-v', '--verbose', action='store_true', help="Watch the AI play")
    a = p.parse_args()

    print(f"Starting game with {a.agent} agent...")
    t0 = time.time()
    clear_cache()
    
    top, moves = play(agent=a.agent, depth=a.depth, verbose=a.verbose)
    
    elapsed = time.time() - t0
    print(f"Max tile: {top} | Total moves: {moves} | Time: {elapsed:.2f}s")