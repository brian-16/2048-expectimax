# 2048-expectimax
Expectimax agent for 2048
Team: Brian Nguyen, Darren Nguyen, Nick Maddi

1. SYSTEM REQUIREMENTS
------------------------------------------------------
- OS: Windows, macOS, or Linux
- Language: Python 3.10+ (Tested on Python 3.15)
- Libraries: numpy, matplotlib, pytest, pandas

2. INSTALLATION INSTRUCTIONS
------------------------------------------------------
1. Open a terminal and navigate to the project folder.
2. Create a virtual environment:
   Windows: python -m venv .venv
   Mac/Linux: python3 -m venv .venv
3. Activate the environment:
   Windows: .\.venv\Scripts\Activate.ps1
   Mac/Linux: source .venv/bin/activate
4. Install dependencies:
   pip install -r requirements.txt
   (If requirements.txt fails, run: pip install numpy matplotlib pytest pandas)

3. HOW TO RUN THE APPLICATION
------------------------------------------------------
To run a single game with the AI and see the final score:
  python main.py --agent expectimax --depth 3

To watch the AI play visually in the terminal:
  python main.py --agent expectimax --depth 3 -v

To run the baseline Greedy agent:
  python main.py --agent greedy

4. EVALUATION (How to reproduce the report data)
------------------------------------------------------
To run the 30 game benchmark and generate data/results.csv:
  python evaluate.py

To generate the comparison graphs from the CSV:
  python data/plot_results.py

No login needed