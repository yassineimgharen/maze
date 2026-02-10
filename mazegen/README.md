# Mazegen - Maze Generation Library

A flexible Python library for generating mazes using various algorithms.

## Installation

```bash
pip install mazegen-1.0.0-py3-none-any.whl
```

# Quick Start
```py
from mazegen import MazeGenerator, Config

# Create configuration
config = Config(
            width: int,
            height: int,
            entry: Tuple[int, int],
            exit: Tuple[int, int],
            output_file: str,
            perfect: bool,
            seed: Optional[int] = None,
            algorithm: Optional[str] = None,
            display_mode: Optional[str] = None)

# Create generator and generate maze
maze = MazeGenerator(config).generate()


# Access the maze
print(maze.grid[0][0])
```

# Accessing Generated Structure
```py
# Access specific cell
cell = maze.get_cell((0, 0))
print(cell.north) True
print(cell.south)  False
print(cell.east)  False
print(cell.west)  False

# Access the grid
grid = maze.grid
for row in grid:
    for cell in row:
        print(cell.north)
        print(cell.south)
        print(cell.east)
        print(cell.west)

# Get maze solution
solution = MazeSolver.solve_maze(maze)
print(solution)  # SENNESSENNESSSENENWNEE
```

# Supported Algorithms

- dfs: Depth-First Search (Recursive Backtracker)
- prims: Prim's Algorithm

# API Reference

## Config
```py
Config(width: int,
            height: int,
            entry: Tuple[int, int],
            exit: Tuple[int, int],
            output_file: str,
            perfect: bool,
            seed: Optional[int] = None,
            algorithm: Optional[str] = None,
            display_mode: Optional[str] = None)
```

## MazeGenerator
```py
MazeGenerator(config: Config)
maze = MazeGenerator(config).generate()
```

## MazeGrid
```py
maze.grid:  List[List[Cell]]
maze.get_cell(position: Tuple[int, int]) -> Cell
```

## Cell
```py
cell.visited: bool
```