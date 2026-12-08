# ui/terminal_ui.py
import os

SIZE = 4

def clear_screen():
    # 'cls' clears Windows, 'clear' clears Mac/Linux
    os.system('cls' if os.name == 'nt' else 'clear')

def render(board, score=0, moves=0, first_render=False):
    if first_render:
        clear_screen() # Clear once at the very start
    else:
        # \033[H moves the cursor to the top-left without erasing the screen
        print("\033[H", end="")

    print(f"Score (Max Tile): {score}  |  Moves: {moves}       ")
    
    lines = ["+" + "------+" * SIZE]
    for row in board:
        cells = []
        for v in row:
            cells.append(f"{v:^6}" if v else "  ·   ")
        lines.append("|" + "|".join(cells) + "|")
        lines.append("+" + "------+" * SIZE)
    print("\n".join(lines))
    
    # Print a few blank lines at the end so the final score doesn't get overwritten
    print("\n\n")