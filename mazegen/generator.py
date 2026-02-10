#!/usr/bin/env python3
from mazegen.config import Config
from .grid import MazeGrid, MIN_MAZE_HEIGHT_FOR_42, MIN_MAZE_WIDTH_FOR_42
from .data_structures import Stack
from typing import Tuple, Any, Union
import random


class MazeGenerator:
    """
    Generate a maze using depth-first search algorithm with backtracking.

    This class implements a maze generation algorithm that uses a randomized
    depth-first search approach with backtracking to create a perfect maze
    (a maze with exactly one path between any two cells).

    Parameters
    ----------
    config : Config
        Configuration object containing maze generation parameters such as
        dimensions, seed, and other settings.

    Attributes
    ----------
    config : Config
        The configuration object used for maze generation.

    Methods
    -------
    generate(step_callback=None)
        Generate a maze grid using the depth-first search algorithm.

    Examples
    --------
    >>> generator = MazeGenerator(config)
    >>> maze = generator.generate()
    """

    def __init__(self, config: Config):
        """Initialize the maze generator with configuration.

        Parameters
        ----------
        config : Config
            Configuration values including dimensions,
            entry/exit points, seed, and algorithm.

        Returns
        -------
        None
            This constructor returns ``None``.
        """
        self.config = config
        self._algorithms: Any = {
            "recursive_backtracker": self._generate_recursive_backtracker,
            "prim": self._generate_prim,
            "dfs": self._generate_recursive_backtracker,
        }

    def open_entry_exit_walls(self, maze: MazeGrid) -> None:
        """Open maze walls at configured entry and exit.

        Parameters
        ----------
        maze : MazeGrid
            Maze grid whose boundary cells are adjusted
            for entry and exit points.

        Returns
        -------
        None
            This method returns ``None``.
        """
        width = self.config.width
        height = self.config.height
        x_entry, y_entry = self.config.entry
        x_exit, y_exit = self.config.exit

        if x_entry == 0:
            maze.get_cell((x_entry, y_entry)).north = False
        elif x_entry == height - 1:
            maze.get_cell((x_entry, y_entry)).south = False
        elif y_entry == 0:
            maze.get_cell((x_entry, y_entry)).west = False
        elif y_entry == width - 1:
            maze.get_cell((x_entry, y_entry)).east = False
        if x_exit == 0:
            maze.get_cell((x_exit, y_exit)).north = False
        elif x_exit == height - 1:
            maze.get_cell((x_exit, y_exit)).south = False
        elif y_exit == 0:
            maze.get_cell((x_exit, y_exit)).west = False
        elif y_exit == width - 1:
            maze.get_cell((x_exit, y_exit)).east = False

    def _generate_prim(self) -> MazeGrid:
        """Generate a maze using Prim's randomized algorithm.

        Returns
        -------
        MazeGrid
            Maze grid with carved passages and open entry/exit walls.
        """
        maze = MazeGrid(self.config)
        self.open_entry_exit_walls(maze)
        start = (0, 0)
        maze.get_cell(start).visited = True
        frontier = maze.get_nieghbors(start)

        while frontier:
            cell = random.choice(frontier)
            frontier.remove(cell)
            visited_neighbors = maze.get_neighbors_visited(cell)
            if not visited_neighbors:
                continue
            neighbor = random.choice(visited_neighbors)
            maze.remove_walls(neighbor, cell)
            maze.get_cell(cell).visited = True

            for n in maze.get_nieghbors(cell):
                if n not in frontier:
                    frontier.append(n)

        return maze

    def _generate_recursive_backtracker(self) -> MazeGrid:
        """Generate a maze via recursive backtracking (DFS) using a stack.

        Returns
        -------
        MazeGrid
            Maze grid with carved passages and open entry/exit walls.
        """
        cell: Union[Tuple[int, int], None] = (0, 0)
        maze = MazeGrid(self.config)
        self.open_entry_exit_walls(maze)
        stack = Stack()
        stack.push(cell)
        while stack.is_empty() is False:
            maze.get_cell(cell).visited = True
            neighbors = maze.get_nieghbors(cell)
            if neighbors:
                cell = random.choice(neighbors)
                maze.remove_walls(stack.peek(), cell)
                stack.push(cell)
            else:
                stack.pop()
                cell = stack.peek()
        return maze

    def generate(
            self,
            ) -> Any:
        """Generate a maze using the configured algorithm and seed.

        Returns
        -------
        MazeGrid
            Generated maze grid instance.

        Notes
        -----
        Prints a warning if the maze is too small to contain the 42 pattern.
        """
        seed = random.randint(1, 1000)
        if self.config.seed is not None:
            seed = self.config.seed
        random.seed(seed)
        maze = self._algorithms[self.config.algorithm]()
        if not maze.has_42_pattern:
            print(f"Warning: Maze is too small for '42' pattern. "
                  f"Minimum size required: {MIN_MAZE_HEIGHT_FOR_42}x"
                  f"{MIN_MAZE_WIDTH_FOR_42} (height x width)")
        return maze
