# CPSC 481 - Final Project: 2048 Expectimax AI
**Team Members:** Brian Nguyen, Darren Nguyen, Nick Maddi

## 1. System Requirements
*   **Operating System:** Windows, macOS, or Linux
*   **Language:** Python 3.9 or higher (Tested on Python 3.15)
*   **Frameworks/Libraries:** Tkinter (built-in), numpy, matplotlib, pandas, pytest

## 2. Installation Instructions

**Step 1:** Open your terminal (Command Prompt, PowerShell, or Terminal).

**Step 2:** Navigate into the project folder. For example:
    cd path/to/your/extracted/folder

**Step 3:** Create a virtual environment (optional but recommended):
    Windows: python -m venv .venv
    Mac/Linux: python3 -m venv .venv

**Step 4:** Activate the virtual environment:
    Windows (PowerShell): .\.venv\Scripts\Activate.ps1
    Windows (CMD): .\.venv\Scripts\activate.bat
    Mac/Linux: source .venv/bin/activate

**Step 5:** Install the required dependencies:
    pip install -r requirements.txt
    (If requirements.txt is missing, run: pip install numpy matplotlib pandas pytest)

## 3. Running the Application

To launch the graphical user interface (GUI) and watch the AI play:
    python gui.py

To run the terminal version of the game:
    python main.py --agent expectimax --depth 3

To run the 30-game evaluation benchmark (generates data for the report):
    python evaluate.py

## 4. Credentials or Test Accounts
Not applicable. This application does not require any login, credentials, or network setup. It runs entirely locally.