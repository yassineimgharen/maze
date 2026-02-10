#!/usr/bin/env python3
"""
Maze Solver module using BFS algorithm.

This module provides functionality to find the shortest path
through a maze from entry to exit.
"""
from typing import List, Tuple
from .grid import MazeGrid


class MazeSolver:
    """
    A class to solve mazes using Breadth-First Search (BFS).

    BFS guarantees finding the shortest path in an unweighted maze.

    Attributes
    ----------
    maze : MazeGrid
        The maze grid to solve.
    """

    def __init__(self, maze: MazeGrid) -> None:
        """
        Initialize the MazeSolver.

        Parameters
        ----------
        maze : MazeGrid
            The maze grid to solve.
        """
        self.maze: MazeGrid = maze

    def _get_valid_neighbors(
        self, row: int, col: int
    ) -> List[Tuple[int, int, str]]:
        """
        Get all valid neighbors (no wall blocking) from current cell.

        Parameters
        ----------
        row : int
            Current row position.
        col : int
            Current column position.

        Returns
        -------
        List[Tuple[int, int, str]]
            List of (row, col, direction) tuples for valid moves.

        Notes
        -----
        Cells that are part of the 42 pattern are excluded.
        """
        neighbors: List[Tuple[int, int, str]] = []
        cell = self.maze.grid[row][col]

        if not cell.north and row > 0:
            if not self.maze.is_42_cell(row - 1, col):
                neighbors.append((row - 1, col, 'N'))

        if not cell.south and row < self.maze.height - 1:
            if not self.maze.is_42_cell(row + 1, col):
                neighbors.append((row + 1, col, 'S'))

        if not cell.east and col < self.maze.width - 1:
            if not self.maze.is_42_cell(row, col + 1):
                neighbors.append((row, col + 1, 'E'))

        if not cell.west and col > 0:
            if not self.maze.is_42_cell(row, col - 1):
                neighbors.append((row, col - 1, 'W'))

        return neighbors

    def solve(self) -> str:
        """
        Find the shortest path from start to end using BFS.

        Returns
        -------
        str
            A string of directions (N, S, E, W) representing the path.
            Returns empty string if no path exists.

        Examples
        --------
        >>> solver = MazeSolver(maze)
        >>> path = solver.solve()
        >>> print(path)  # e.g., "SSEEENNNEE"
        """
        start: Tuple[int, int] = self.maze.start
        end: Tuple[int, int] = self.maze.end

        queue: list[Tuple[int, int, str]] = []
        queue.append((start[0], start[1], ""))

        visited: set[Tuple[int, int]] = set()
        visited.add(start)

        while queue:
            row, col, path = queue.pop(0)

            if (row, col) == end:
                return path

            for next_row, next_col, direction in self._get_valid_neighbors(
                row, col
            ):
                if (next_row, next_col) not in visited:
                    visited.add((next_row, next_col))
                    queue.append((next_row, next_col, path + direction))

        return ""

    @staticmethod
    def solve_maze(maze: MazeGrid) -> str:
        """
        Static method to solve a maze.

        Parameters
        ----------
        maze : MazeGrid
            The maze grid to solve.

        Returns
        -------
        str
            A string of directions (N, S, E, W) representing the path.
        """
        solver = MazeSolver(maze)
        return solver.solve()
