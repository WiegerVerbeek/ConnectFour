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

You can play Connect Four in two versions:

| Version | Description | Command |
|---|---|---|
| 🎮 **PyGame** | A graphical game window | `python playConnectFour.py` |
| 💻 **Terminal** | A text version, played in your terminal | `python playConnectFour_terminal.py` |

Run the command in your terminal from the project folder, with your virtual environment activated.
Using uv? Put `uv run` in front of the command, for example:
```bash
uv run python playConnectFour.py
```

## How to play the game

In both versions, you are **Player 1** and make the first move. The computer is **Player 2**.
Take turns dropping discs and try to get four in a row before the computer does!

### 🎮 PyGame version

You play with the 🔴 **red** discs; the computer plays with the 🟡 **yellow** discs.

**During a round**
| Action | Key |
|---|---|
| Move your disc left | `A` or `←` |
| Move your disc right | `D` or `→` |
| Drop your disc | `Enter` |
| Restart the round | `R` |

After you drop your disc, wait for the computer to make its move. Then it's your turn again.

**After a round**
| Action | Key |
|---|---|
| Play a new round | `Enter` |
| Quit the game | `Esc` |

### 💻 Terminal version

The board is printed as a grid of numbers:
- `0` is an empty spot
- `1` is your disc
- `2` is the computer's disc

**Your turn**
1. Type the number of the column where you want to drop your disc (`1` to `7`).
2. Press `Enter`.
3. The board is printed again with your `1` in the lowest empty spot of that column.

The computer then makes its move, and the board is printed again with its `2`.

**After a round**
- Type `y` and press `Enter` to play a new round.
- Type `n` (or anything else) and press `Enter` to quit.
