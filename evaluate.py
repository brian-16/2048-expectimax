# evaluate.py
import time
import csv
import os
from game.board import new_board, add_random_tile, is_game_over, max_tile, MOVES
from agent.expectimax import best_move as expectimax_move, clear_cache
from agent import greedy

def play_one_game(agent_type, depth=3):
    """Plays one full game and returns stats."""
    board = add_random_tile(add_random_tile(new_board()))
    moves = 0
    
    # Clear cache per game so memory doesn't balloon
    if agent_type == 'expectimax':
        clear_cache()

    start_time = time.time()
    
    while not is_game_over(board):
        if agent_type == 'expectimax':
            choice = expectimax_move(board, depth)
        else:
            choice = greedy.best_move(board)
            
        if choice is None:
            break
            
        board = MOVES[choice](board)
        board = add_random_tile(board)
        moves += 1
        
    end_time = time.time()
    top_tile = max_tile(board)
    
    return {
        'agent': agent_type,
        'max_tile': top_tile,
        'moves': moves,
        'time_seconds': round(end_time - start_time, 2),
        'reached_2048': top_tile >= 2048
    }

def run_evaluation(num_games=30):
    results = []
    
    print(f"Running {num_games} games for Greedy Baseline...")
    for i in range(num_games):
        res = play_one_game('greedy')
        results.append(res)
        print(f"  Game {i+1}/{num_games}: Max Tile = {res['max_tile']}")
        
    print(f"\nRunning {num_games} games for Expectimax (Depth 3)...")
    for i in range(num_games):
        res = play_one_game('expectimax', depth=3)
        results.append(res)
        print(f"  Game {i+1}/{num_games}: Max Tile = {res['max_tile']} ({res['time_seconds']}s)")

    # Save to CSV
    os.makedirs('data', exist_ok=True)
    filepath = 'data/results.csv'
    with open(filepath, 'w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=results[0].keys())
        writer.writeheader()
        writer.writerows(results)
        
    print(f"\nEvaluation complete! Data saved to {filepath}")
    
    # Print Summary for the report
    print("\n" + "="*40)
    print("SUMMARY FOR REPORT")
    print("="*40)
    
    for agent_type in ['greedy', 'expectimax']:
        agent_results = [r for r in results if r['agent'] == agent_type]
        avg_tile = sum(r['max_tile'] for r in agent_results) / len(agent_results)
        avg_time = sum(r['time_seconds'] for r in agent_results) / len(agent_results)
        win_rate = sum(1 for r in agent_results if r['reached_2048']) / len(agent_results) * 100
        
        print(f"[{agent_type.upper()}]")
        print(f"  Average Max Tile: {avg_tile:.1f}")
        print(f"  Average Time per Game: {avg_time:.2f}s")
        print(f"  Win Rate (2048): {win_rate:.1f}%")
        print("-" * 20)

if __name__ == '__main__':
    run_evaluation(num_games=30)