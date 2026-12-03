# ConnectFour
#### Welcome to my version of the well-know board game Connect Four! 
#### Below you can find the instructions on how to install and play the game. Have fun!

## How to install
### 1. Download the code
Clone the repository:
```bash
git clone https://github.com/<your-username>/ConnectFour.git
cd ConnectFour
```
or click **Code → Download ZIP** on GitHub, unzip it, and open a terminal in the unzipped folder.

### 2a. Install with uv (recommended)
```bash
uv sync
uv run python main.py
```
uv downloads the correct Python version, creates a virtual environment and installs the exact versions from `uv.lock`.

### 2b. Install with pip
1. **Create a virtual environment:**
   ```bash
   # Windows
   py -m venv .venv
   # macOS / Linux
   python3 -m venv .venv
   ```
2. **Activate it:**
   ```bash
   # Windows (PowerShell)
   .venv\Scripts\Activate.ps1
   # Windows (Command Prompt)
   .venv\Scripts\activate.bat
   # macOS / Linux
   source .venv/bin/activate
   ```
   Your terminal prompt should now start with `(.venv)`.

   > **Windows tip:** if PowerShell says *"running scripts is disabled on this system"*, run
   > `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` once, then try again.

3. **Install the game and its dependencies from `pyproject.toml`:**
   ```bash
   python -m pip install --upgrade pip
   pip install -e .
   ```
   The `-e` (editable) flag means changes you make to the code take effect right away, without reinstalling.



## How to launch the game
There are two ways to launch the game. 
The first is using the PyGame interface. 
The second way is to play the game in the therminal.

1. PyGame interface
In the terminal, write
'''bash
python playConnectFour.py
'''

2. In terminal
In the terminal write
'''bash
python playConnectFour_terminal.py
'''

## How to play the game
Now that you have launched the game, it is time to play! 
Depending on which version you have launched, there are two ways to play the game.

1. PyGame interface
You are Player 1 and control the red discs. 
Move the disc to the desired column with the A and D keys or the left and right arrow keys on your keyboard.
Decided your move? Press enter to drop your disc in the desired column.
It is now the turn of the computer with the yellow discs. Wait for it to make its turn.
Now you can play again! Good luck and see if you can beat the computer.

Finished a round? You can press enter to play a new round, or the escape key to quit the game.
Made a mistake and want to restart the game during a round? Press r!

2. In terminal
The game is printed as an array of zeros. 
You are player 1 and make the first move. 
Type in the number of the column you want to make your move in. The columns are numbered 1 through 7.
Press enter when you have typed in the column number.
The gameboard is reprinted. Where you have placed your move a 0 is replaced to a 1, at the lowest spot in the grid.
The computer now makes its turn as player 2.
The gameboard is reprinted again with a 0 replaced by a 2 where the computer has made its move.

Finsished a round? Type y and press enter to play a new round, type n or any other key and press enter to exit the game.

