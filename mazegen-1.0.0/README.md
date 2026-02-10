*This project has been created as part of the 42 curriculum by tessaadi, yaimghar"

Reads options from a text file (config file).
Generates a maze using those options.
Saves the maze into an output file in a special text format (with hex digits).
Can show the maze on screen (terminal or graphical window).
Organizes the maze logic so it can be reused later as a separate library.

# config.txt
WIDTH → number of columns (cells) of the maze.
HEIGHT → number of rows (cells).
ENTRY → coordinates of the start cell, like ENTRY=0,0.
EXIT → coordinates of the end cell, like EXIT=19,14.
OUTPUT_FILE → name of the file where you write the maze.  -> mssg if file not exists 
PERFECT → True or False (whether there is exactly one path from start to end).

# Description
A-Maze-ing is a maze generation and visualization project that:
- Reads configuration from a text file (`config.txt`)
- Generates perfect or imperfect mazes using the **Recursive Backtracking Algorithm**
- Saves mazes in hexadecimal format to an output file
- Displays mazes graphically using the MLX library
- Allows interactive gameplay: navigate from entry to exit!

# Instructions

## Setup
```bash
git clone <repository-url>
cd new

# Create and activate virtual environment
python -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

## Usage
```bash
# Run with default config
make run

# Or run directly
python a_maze_ing.py config.txt
```

## Controls
| Key | Action |
|-----|--------|
| **WASD** / **Arrows** | Move player |
| **P** | Toggle path display ON/OFF |
| **G** | Generate a NEW random maze |
| **R** | Reset player to start |
| **C** | Change walls color |
| **Q** / **ESC** | Quit the program |

# Resources
- [Maze Generation: Recursive Backtracking](https://weblog.jamisbuck.org/2010/12/27/maze-generation-recursive-backtracking.html)
- [MLX Documentation](https://harm-smits.github.io/42docs/libs/minilibx)


# maze
Up (North), Right (East), Down (South), Left (West)

0 → 0000 → all walls open.
F → 1111 → all walls closed.
3 → 0011 → North + East closed, South + West open.
A → 1010 → East + West closed, North + South open
-----limn lt7t lisr lfoq-----

# Makefile
mypy . : type checking for hints in all file code
flake8 . : style checking

1- warnings
--warn-return-any : warn if a function returns Any type
--disallow-untyped-defs : warn if a function has no type hints
--warn-unused-ignores : warn if there are unused type ignore comments ex: x=10 # type: ignore
    ex : x: int = "hello" # type: ignore = warn && like x = "hello" # type: ignore = warn 
--ignore-missing-imports : ignore imports that mypy cannot find stubs for
    ex : Mypy will not show errors about “missing types for mlx”.

2- lint
Looks at your code,
Finds style issues, bad patterns, and some bugs, its like flake8 + mypy
*** __pycache__ ***
Created automatically by Python when you run code.
It stores compiled .pyc files to make imports faster.
You never edit it by hand; it can always be deleted safely.
.py = your source code.
.pyc (in __pycache__) = compiled version Python reuses for speed.
*** .mypy_cache ***
Created automatically by mypy when it checks your types.
It stores analysis results so future mypy runs are faster.
Also safe to delete anytime


# venv
venv has its own Python interpreter and libraries.
why need it to avoid package conflicts
Different projects may need different versions of the same library.
example : You install packages globally with pip install ....
          All projects share the same versions.
          One project may need mypy==1.10, another needs mypy==1.5 → conflicts.

❌ Without venv:
Project A → Django 3.2
Project B → Django 5.0

Installing one breaks the other

✔️ With venv:
venv_A → Django 3.2
venv_B → Django 5.0
*** install venv ***
cd my_project
python -m venv venv
source venv/bin/activate

# seed
A starting number you give to the random generator.
Same config + same seed → exact same maze again.
Same config + different seed (or no seed) → different maze.


# valid maza
If A’s east side is open → B’s west side must also be open.
If A’s east side is closed → B’s west side must also be closed.
PERFECT=True → exactly one path from ENTRY to EXIT.
PERFECT=False → multiple paths may exist from ENTRY to EXIT.
HEIGHT and WIDTH must be at least 3. OR Print a message (Maze too small to draw 42 pattern)

Start with value = 0.
Check each side in turn:
North closed → value += 1
East closed → value += 2
South closed → value += 4
West closed → value += 8

# read config
with open() as f: with : automatically closes file after block
perfect=self.values["PERFECT"] // error if perfect not in config
perfect=self.values.get("PERFECT") // none if perfect not in config

# grid
grid = [
    [Cell(), Cell(), Cell()],   # row 0
    [Cell(), Cell(), Cell()],   # row 1
    [Cell(), Cell(), Cell()],   # row 2
]
get_cell(0,1) → grid[0][1]  # row 1, column 0

# Visual Walkthrough: 3x3 Maze
┌───┬───┬───┐
│0,0│0,1│0,2│   All walls closed
├───┼───┼───┤   
│1,0│1,1│1,2│   stack = [(0,0)]
├───┼───┼───┤   cell = (0,0)
│2,0│2,1│2,2│
└───┴───┴───┘


Mark (0,0) visited
neighbors = [(1,0), (0,1)]  ← South and East
Pick randomly: (0,1)
Remove wall between (0,0) and (0,1)
Push (0,1) to stack
Step 1: At (0,0)
┌───────┬───┐
│0,0 0,1│0,2│   ← Wall removed!
├───┼───┼───┤   
│1,0│1,1│1,2│   stack = [(0,0), (0,1)]
├───┼───┼───┤   cell = (0,1)
│2,0│2,1│2,2│
└───┴───┴───┘



Mark (0,1) visited
neighbors = [(1,1), (0,2)]  ← South and East (West is visited)
Pick randomly: (1,1)
Remove wall between (0,1) and (1,1)
Step 2: At (0,1)
┌───────┬───┐
│0,0 0,1│0,2│   
├───┤   ├───┤   ← Wall removed between (0,1) and (1,1)
│1,0│1,1│1,2│   stack = [(0,0), (0,1), (1,1)]
├───┼───┼───┤   cell = (1,1)
│2,0│2,1│2,2│
└───┴───┴───┘




Mark (1,1) visited
neighbors = [(0,2), (2,1), (1,0), (1,2)]  ← All 4 directions possible
Pick randomly: (2,1)
Remove wall between (1,1) and (2,1)
Step 3: At (1,1)
┌───────┬───┐
│0,0 0,1│0,2│   
├───┤   ├───┤   
│1,0│1,1│1,2│   stack = [(0,0), (0,1), (1,1), (2,1)]
├───┤   ├───┤   ← Wall removed
│2,0│2,1│2,2│   cell = (2,1)
└───┴───┴───┘



Dead End Example: At (2,2)
Mark (2,2) visited
neighbors = []  ← All neighbors visited!

BACKTRACK:
stack.pop()  → remove (2,2)
cell = stack.peek()  → go back to (2,1)

Now we're at (2,1) again, check its neighbors...
final result:
┌───────────────┐
│0,0 0,1 0,2    │
├───┤   └───┐   │
│1,0│1,1    │1,2│
│   ├───────┘   │
│2,0 2,1 2,2    │
└───────────────┘
All cells visited, stack empty, maze complete!


#sammary
1-Start at cell (0,0)
2-Mark current cell as visited
3-Find unvisited neighbors
4-If neighbors exist:
5-Pick one randomly
6-Remove wall between current and chosen cell
7-Move to chosen cell
8-Push it to stack
9-If no neighbors (dead end):
10-Pop stack (remove current cell)
11-Go back to previous cell (backtrack)
12-Repeat until stack is empty
13-Result: A perfect maze (one path between any two cells)


# mlx
MLX (MiniLibX) is a simple graphics library. It lets you:
Open a window on screen
Draw pixels (dots) in the window
Detect keyboard and mouse input

#   Play
R	Reset player to start
G	Generate a NEW random maze!
Q   Quit the program
P   Toggle path display ON/OFF


# maze display

# Project Pipeline:
```py
[ Config Parser ]
        ↓
[ MazeGenerator (core, reusable, tested) ]
        ↓
[ Solver (shortest path) ]
        ↓
[ Output Encoder (hex format) ]
        ↓
[ Visual Renderer ]
```


# Project Architecture:

```sh
┌──────────────────────┐
│  a_maze_ing.py       │  ← CLI entry point (thin)
└─────────┬────────────┘
          ↓
┌──────────────────────┐
| ┌──────────────────┐ |
| │  ConfigParser    │ |  ← config.txt validation
| └────────┬─────────┘ |
|          ↓           |
|──────────────────────|
│  MazeGenerator       │  ← core reusable engine (PACKAGE)
│  + MazeCell          │
│  + MazeGrid          │
└─────────┬────────────┘
          ↓
┌──────────────────────┐
│  OutputEncoder       │  ← hex + file writing
└─────────┬────────────┘
          ↓
┌──────────────────────┐
│  Renderer            │  ← MLX display
└──────────────────────┘

```

# Back Trucking Algorithme:
1. first start from entry 
2. create 4 posibilities cells
    - if cell = (2,5)
    - 4 posibilities is 
    (x , y)
    x for height
    y for width
          (1,5)
    (2,4) (2,5) (2,6)
          (3,5)
3. i delete the impossible cells
4. i delete the visited cells 
5. i chosse randomlly 1 cell

## Recources
```h
- https://weblog.jamisbuck.org/2010/12/27/maze-generation-recursive-backtracking.html
```

# play
R  Reset player to start
G  Generate a NEW random maze!
Q  Quit the program
P  Toggle path display ON/OFF
C  Change walls color