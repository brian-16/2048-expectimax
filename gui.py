# gui.py
import tkinter as tk
from tkinter import ttk

from game.board import new_board, add_random_tile, is_game_over, max_tile, MOVES
from agent.expectimax import best_move as expectimax_move, clear_cache
from agent import greedy

# --- Colors for the tiles ---
COLORS = {
    0: "#cdc1b4", 2: "#eee4da", 4: "#ede0c8", 8: "#f2b179",
    16: "#f59563", 32: "#f67c5f", 64: "#f65e3b", 128: "#edcf72",
    256: "#edcc61", 512: "#edc850", 1024: "#edc53f", 2048: "#edc22e"
}
TEXT_COLORS = {0: "#cdc1b4", 2: "#776e65", 4: "#776e65"}
BG_COLOR = "#bbada0"

class Game2048GUI:
    def __init__(self, root):
        self.root = root
        self.root.title("AI 2048 - CPSC 481")
        self.root.geometry("600x650")
        self.root.configure(bg=BG_COLOR)
        
        # --- UI Controls ---
        control_frame = tk.Frame(root, bg=BG_COLOR)
        control_frame.pack(pady=10)
        
        tk.Label(control_frame, text="Agent:", bg=BG_COLOR, font=("Arial", 12)).grid(row=0, column=0)
        self.agent_var = tk.StringVar(value="expectimax")
        ttk.Combobox(control_frame, textvariable=self.agent_var, values=["greedy", "expectimax"], state="readonly", width=10).grid(row=0, column=1, padx=5)
        
        tk.Label(control_frame, text="Depth:", bg=BG_COLOR, font=("Arial", 12)).grid(row=0, column=2)
        self.depth_var = tk.IntVar(value=3)
        ttk.Combobox(control_frame, textvariable=self.depth_var, values=[1, 2, 3], state="readonly", width=5).grid(row=0, column=3, padx=5)
        
        self.btn_play = tk.Button(control_frame, text="Auto Play", command=self.toggle_play, bg="#8f7a66", fg="white", font=("Arial", 12, "bold"))
        self.btn_play.grid(row=0, column=4, padx=10)
        
        self.btn_step = tk.Button(control_frame, text="Step", command=self.step, bg="#8f7a66", fg="white", font=("Arial", 12, "bold"))
        self.btn_step.grid(row=0, column=5, padx=5)

        # NEW: Reset Button
        self.btn_reset = tk.Button(control_frame, text="Reset", command=self.reset_game, bg="#c94f4f", fg="white", font=("Arial", 12, "bold"))
        self.btn_reset.grid(row=0, column=6, padx=5)

        # --- Status Bar ---
        self.status_label = tk.Label(root, text="Score: 0 | Moves: 0", bg=BG_COLOR, fg="white", font=("Arial", 16, "bold"))
        self.status_label.pack(pady=5)

        # --- The Grid ---
        self.grid_frame = tk.Frame(root, bg=BG_COLOR)
        self.grid_frame.pack(pady=10)
        self.labels = [[None for _ in range(4)] for _ in range(4)]
        
        for r in range(4):
            for c in range(4):
                lbl = tk.Label(self.grid_frame, text="", width=4, height=2, font=("Helvetica", 24, "bold"), relief="flat")
                lbl.grid(row=r, column=c, padx=5, pady=5)
                self.labels[r][c] = lbl

        self.is_playing = False
        self.reset_game() # Initialize the game

    def reset_game(self):
        """Resets the board to a fresh state."""
        self.is_playing = False
        self.btn_play.config(text="Auto Play")
        self.board = new_board()
        self.board = add_random_tile(add_random_tile(self.board))
        self.moves = 0
        clear_cache() # Clear the AI's memory
        self.draw_board()

    def draw_board(self):
        for r in range(4):
            for c in range(4):
                val = self.board[r][c]
                color = COLORS.get(val, "#3c3a32")
                text_color = TEXT_COLORS.get(val, "white")
                self.labels[r][c].config(text=str(val) if val != 0 else "", bg=color, fg=text_color)
        
        self.status_label.config(text=f"Score: {max_tile(self.board)} | Moves: {self.moves}")
        
        if is_game_over(self.board):
            self.status_label.config(text=f"Game Over! Final Score: {max_tile(self.board)}")
            self.is_playing = False
            self.btn_play.config(text="Auto Play")

    def step(self):
        if is_game_over(self.board):
            return
            
        if self.agent_var.get() == "expectimax":
            choice = expectimax_move(self.board, depth=self.depth_var.get())
        else:
            choice = greedy.best_move(self.board)
            
        if choice:
            self.board = MOVES[choice](self.board)
            self.board = add_random_tile(self.board)
            self.moves += 1
            self.draw_board()

    def toggle_play(self):
        if is_game_over(self.board):
            return
        self.is_playing = not self.is_playing
        self.btn_play.config(text="Stop" if self.is_playing else "Auto Play")
        if self.is_playing:
            self.auto_play()

    def auto_play(self):
        if self.is_playing:
            self.step()
            # Delay between moves so you can watch it
            self.root.after(150, self.auto_play)

if __name__ == "__main__":
    root = tk.Tk()
    app = Game2048GUI(root)
    root.mainloop()