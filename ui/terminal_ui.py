# ui/terminal_ui.py
from game.board import SIZE

def render(board):
    lines = ["+" + "------+" * SIZE]
    for row in board:
        cells = []
        for v in row:
            cells.append(f"{v:^6}" if v else "  ·   ")
        lines.append("|" + "|".join(cells) + "|")
        lines.append("+" + "------+" * SIZE)
    return "\n".join(lines)