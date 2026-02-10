*This project has been created as part of the 42 curriculum*

tessaadi, yaimghar.

# Description

**A-Maze-ing** is a maze generation and visualization project written in Python.
It is built around a reusable library (`mazegen`) and a small front-end that:

- Reads maze options from a configuration text file (`config.txt`).
- Generates a **perfect or imperfect maze** using a configurable algorithm.
- Always tries to embed the mandatory **"42" pattern** in the center of the maze
        (or prints a warning when the maze is too small).
- Saves the maze to an output file in a compact hexadecimal text format.
- Displays the maze in a graphical window using **MiniLibX (MLX)** and lets the
        player move from entry to exit using the keyboard.

The logic for parsing configuration, generating mazes and solving them is
organized as a standalone, reusable Python package so it can be imported by
other projects, scripts or tests.

# Instructions

## Requirements

- Python ≥ 3.10
- A working MiniLibX setup on your system (as provided in the 42 environment).

## Installation

From the repository root:

```bash
# Create virtual environment (optional but recommended)
python3 -m venv venv
source venv/bin/activate

# Install Python dependencies and local wheels
make install
```

## Running the project

```bash
# Using the default configuration file
make run

# Or explicitly
python3 a_maze_ing.py config.txt
```

The program will:

1. Read configuration from `config.txt`.
2. Generate a maze according to the chosen algorithm.
3. Solve the maze to get a path from entry to exit.
4. Open an MLX window and display the maze and the (optional) solution path.

## Controls (MLX window)

| Key                | Action                              |
|--------------------|-------------------------------------|
| **Arrows / WASD**  | Move the player                     |
| **P**              | Toggle solution path ON/OFF         |
| **G**              | Generate a new random maze          |
| **R**              | Reset player to the start cell      |
| **C**              | Cycle through wall colors           |
| **Q** / **ESC**    | Quit the program                    |

## Cleaning

```bash
make clean  # Remove caches / build artifacts
```

# Configuration File

The project uses a plain-text configuration file named `config.txt` located at
the repository root. Lines starting with `#` are comments.

Current example:

```text
WIDTH=25
HEIGHT=25
ENTRY=0,0
EXIT=22,24
OUTPUT_FILE=maze.txt
PERFECT=True
SEED=42
ALGORITHM=recursive_backtracker
DISPLAY_MODE=MLX
```

## Keys and semantics

- `WIDTH` (int)
        - Number of **columns** (cells) in the maze grid.
        - Must be ≥ 3; a larger width is required to fit the "42" pattern.

- `HEIGHT` (int)
        - Number of **rows** (cells) in the maze grid.
        - Must be ≥ 3; a larger height is required to fit the "42" pattern.

- `ENTRY` (`x,y`)
        - Coordinates of the entrance cell.
        - `x` is the row (0 is top), `y` is the column (0 is left).
        - Must be located on the maze **border**; the corresponding wall will be
                opened automatically.

- `EXIT` (`x,y`)
        - Coordinates of the exit cell, with the same conventions as `ENTRY`.
        - Must also be on the maze border; its outer wall will be opened.

- `OUTPUT_FILE` (string)
        - Path to the text file where the maze is saved.
        - The maze is encoded row by row using hexadecimal digits representing the
                open/closed walls of each cell.

- `PERFECT` (`True` / `False`)
        - `True`: the generator creates a **perfect maze** (exactly one simple path
                between any two cells; in particular, exactly one path from entry to exit).
        - `False`: allows extra loops, so multiple different paths may connect entry
                and exit.

- `SEED` (int, optional)
        - Seed for Python's pseudo-random generator.
        - Same config + same `SEED` → exactly the same maze.
        - Different `SEED` (or no seed) → different maze each run.

- `ALGORITHM` (string, optional)
        - Name of the algorithm used to generate the maze.
        - Supported values in this project:
                - `recursive_backtracker` (default)
                - `dfs` (alias of `recursive_backtracker`)
                - `prim` (Prim's randomized algorithm)

- `DISPLAY_MODE` (string, optional)
        - Visualization mode; for this project, only `MLX` is accepted.
        - The configuration parser rejects any other value.

If the maze dimensions are too small to embed the mandatory "42" pattern, the
generator prints a warning and still produces a valid maze, just without the
pattern.

# Maze Algorithm

## Chosen algorithm

The **default and chosen algorithm** for this project is the
**Recursive Backtracker**, implemented as a depth‑first search (DFS) with
backtracking. It is exposed through `MazeGenerator._generate_recursive_backtracker`
and selected via `ALGORITHM=recursive_backtracker` (or `dfs`).

High-level idea:

1. Start from an initial cell (top-left corner).
2. Mark it as visited.
3. While there are cells on the stack:
         - Look for unvisited neighbours.
         - If any exist, pick one randomly, remove the wall between current and
                 neighbour, push the neighbour and continue from there.
         - If none exist, pop from the stack (backtrack) to the previous cell.

This process visits every cell exactly once and carves a **perfect maze**.

## Reason for choosing this algorithm

- **Simplicity and clarity**: The algorithm is easy to describe, visualize and
        implement using a stack, which makes it ideal for an educational 42 project.
- **Perfect mazes by design**: Recursive backtracker naturally produces mazes
        with exactly one simple path between any two cells, which matches the
        `PERFECT=True` requirement.
- **Good visual results**: The generated mazes look interesting and "human‑like"
        (long corridors mixed with branches), especially when displayed in MLX.
- **Performance**: It runs in linear time in the number of cells and fits
        comfortably within the constraints of the project.

Prim's algorithm (`ALGORITHM=prim`) is also implemented as an alternative, but
recursive backtracker is the main algorithm used for grading and testing.

# Maze Generator Reusable Module (`mazegen`)

The core maze logic is packaged as a reusable Python module named `mazegen`.
It can be installed from the provided wheel and imported in other projects.

## Public API (overview)

```python
from mazegen import MazeGenerator, MazeSolver
from mazegen.config import Config

config = Config(
                width=25,
                height=25,
                entry=(0, 0),
                exit=(22, 24),
                output_file="maze.txt",
                perfect=True,
                seed=42,
                algorithm="recursive_backtracker",
                display_mode="MLX",
)

maze = MazeGenerator(config).generate()
path = MazeSolver.solve_maze(maze)  # e.g. "SENNESS..."
```

### Main components

- `Config`
        - Dataclass-like configuration model used across the project.
        - Validates and stores all values coming from `config.txt`.

- `MazeGenerator`
        - Entry point for maze creation.
        - Selects the appropriate algorithm (`recursive_backtracker`, `prim`, ...)
                based on `config.algorithm`.
        - Ensures entry/exit walls are opened and the optional "42" pattern is
                embedded when the maze is large enough.

- `MazeGrid`
        - 2D grid of `Cell` objects representing the maze.
        - Exposes helpers such as `get_cell`, `get_neighbors`, `remove_walls`, etc.

- `Cell`
        - Represents one cell in the grid, with boolean flags for the four walls
                (`north`, `south`, `east`, `west`) and a `visited` flag.

- `MazeSolver`
        - Provides `solve_maze(maze: MazeGrid) -> str`, returning a string of
                directions (`N`, `S`, `E`, `W`) forming a valid path from entry to exit.
        - The MLX renderer uses this path to optionally draw the yellow solution
        	trail.

Because this logic is independent from MLX and from the command‑line interface,
it can be reused in unit tests, scripts or other visualization front‑ends.

# Resources

## External references

- **Maze generation (Recursive Backtracking)** –
        <https://weblog.jamisbuck.org/2010/12/27/maze-generation-recursive-backtracking.html>
- **MiniLibX (MLX) documentation** –
        <https://harm-smits.github.io/42docs/libs/minilibx>
- **Python documentation** – Official docs for standard library modules used
        in this project (<https://docs.python.org/>).

## Use of AI tools

We used AI assistance (GitHub Copilot / GPT‑based models) during development.


# Team and Project Management

## Roles of each team member

- **tessaadi**
        - Core maze generation algorithms (`MazeGenerator`, `MazeGrid`, `Cell`).
        - Configuration parsing and validation logic.
        - Hexadecimal maze encoding and file output.

- **yaimghar**
        - MLX graphical renderer (`mlx_display.py`), player controls and animations.
        - Integration of the "42" pattern into the visual representation.
        - Tooling: `Makefile`, `mypy` / `flake8` , `solver` integration and virtualenv setup.

## Planning and its evolution

Initial planning (high‑level):

1. **Phase 1 – Config & core data structures**
         - Define `Config`, `MazeGrid`, and `Cell`.
         - Implement basic validation of `config.txt`.

2. **Phase 2 – Maze generation algorithms**
         - Implement recursive backtracker (DFS) and ensure it produces perfect
                 mazes.
         - Add Prim's algorithm as an alternative.

3. **Phase 3 – Solver and output format**
         - Implement BFS‑based solver to produce a path string.
         - Implement hexadecimal encoder for saving mazes to disk.

4. **Phase 4 – MLX renderer and controls**
         - Display the maze, path and player in a window.
         - Add keyboard controls and basic animations.

5. **Phase 5 – "42" pattern and polish**
         - Add pattern placement in the maze center and forbid walking on it.
         - Improve error handling, documentation and command‑line interface.

During development, phases 2 and 4 overlapped: some rendering decisions
influenced how the grid and solver APIs were designed. The "42" pattern was
introduced after a first working version of the project, which required small
adjustments to the generator, solver and renderer.

## What worked well

- Designing around a **reusable `mazegen` package** kept the project modular
        and made it easier to test generation and solving separately from MLX.
- Using a **single source of truth** (`Config`) for settings reduced the number
        of bugs caused by mismatched parameters between components.
- Type checking with **mypy** and linting with **flake8** caught several issues
        early (missing type hints, dead code, small logic mistakes).

## What could be improved

- Add a more extensive **unit test suite** for corner cases: very small mazes,
        extreme aspect ratios, invalid configs, etc.
- Improve the **error messages** shown to the user when `config.txt` is
        invalid (e.g. show all errors at once instead of failing on the first one).
- Provide an additional **ASCII‑only renderer** for environments without MLX.

## Tools used

- **Git** and GitHub for version control and collaboration.
- **Python virtualenv** (`venv`) to isolate dependencies.
- **Makefile** with targets like `make run`, `make install`, `make clean` for
        a simple workflow.
- **mypy** for static type checking and **flake8** for style/lint checks.
- **VS Code / 42 IDE** with Python and MLX extensions.
- **GitHub Copilot / GPT‑based assistant** to speed up boilerplate writing and
        documentation, always under human review.

Other relevant details (such as internal algorithm walkthroughs, backtracking
examples, and MLX notes) are kept inside the source code as docstrings and
comments to keep this `README.md` focused on the project overview and grading
requirements.
