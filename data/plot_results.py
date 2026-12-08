# data/plot_results.py
import pandas as pd
import matplotlib.pyplot as plt
import os

def create_charts():
    # Load the data
    df = pd.read_csv('results.csv')
    
    # 1. Boxplot for Max Tile Distribution
    plt.figure(figsize=(8, 6))
    df.boxplot(column='max_tile', by='agent', grid=False)
    plt.title('Distribution of Max Tile Reached')
    plt.suptitle('') # Remove default subtitle
    plt.ylabel('Max Tile')
    plt.xlabel('Agent')
    plt.savefig('max_tile_comparison.png')
    print("Saved max_tile_comparison.png")
    
    # 2. Bar chart for Win Rate
    win_rates = df.groupby('agent')['reached_2048'].mean() * 100
    plt.figure(figsize=(8, 6))
    win_rates.plot(kind='bar', color=['gray', 'blue'])
    plt.title('Percentage of Games Reaching 2048')
    plt.ylabel('Win Rate (%)')
    plt.ylim(0, 100)
    plt.xticks(rotation=0)
    plt.savefig('win_rate_comparison.png')
    print("Saved win_rate_comparison.png")

if __name__ == '__main__':
    # Move up one directory so it can find data/results.csv
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    create_charts()