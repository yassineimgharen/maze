#!/usr/bin/env python3
from .cell import Cell
from typing import Any, List, Tuple, Set
from .config import Config


PATTERN_42: List[List[int]] = [
    [0, 3, 5, 6, 7],
    [0, 3, 7],
    [0, 1, 2, 3, 5, 6, 7],
    [3, 5],
    [3, 5, 6, 7],
]

PATTERN_42_HEIGHT: int = 5
PATTERN_42_WIDTH: int = 8

MIN_MAZE_HEIGHT_FOR_42: int = PATTERN_42_HEIGHT + 2
MIN_MAZE_WIDTH_FOR_42: int = PATTERN_42_WIDTH + 2


class MazeGrid:
    """Grid wrapper holding maze cells and metadata.

    Attributes
    ----------
    width : int
        Number of columns in the maze.
    height : int
        Number of rows in the maze.
    start : tuple[int, int]
        Entry coordinate (row, column).
    end : tuple[int, int]
        Exit coordinate (row, column).
    grid : list[list[Cell]]
        2D list of `Cell` instances representing the maze layout.
    pattern_42_cells : set[tuple[int, int]]
        Set of (row, col) coordinates that are part of the 42 pattern.
    has_42_pattern : bool
        True if the maze contains the 42 pattern.
    """

    def __init__(self, config: Config):
        """Initialize the grid from configuration.

        Parameters
        ----------
        config : Config
            Configuration supplying dimensions and entry/exit coordinates.

        Returns
        -------
        None
            This constructor returns ``None``.
        """
        self.width = config.width
        self.height = config.height
        self.start = config.entry
        self.end = config.exit
        self.grid: List[List[Cell]] = [
            [Cell() for _ in range(self.width)] for _ in range(self.height)
        ]
        self.pattern_42_cells: Set[Tuple[int, int]] = set()
        self.has_42_pattern: bool = False
        self._place_42_pattern()

    def can_fit_42_pattern(self) -> bool:
        """Check if the maze is large enough to fit the 42 pattern.

        Returns
        -------
        bool
            True if the maze can fit the 42 pattern, False otherwise.
        """
        return (self.height >= MIN_MAZE_HEIGHT_FOR_42 and
                self.width >= MIN_MAZE_WIDTH_FOR_42)

    def _place_42_pattern(self) -> None:
        """Place the 42 pattern in the center of the maze.

        The pattern cells will have all walls intact (closed)
        and will be marked as visited so the generator skips them.

        Returns
        -------
        None
            This method returns ``None``.
        """
        if not self.can_fit_42_pattern():
            return

        start_row = (self.height - PATTERN_42_HEIGHT) // 2
        start_col = (self.width - PATTERN_42_WIDTH) // 2

        for row_offset, cols in enumerate(PATTERN_42):
            for col_offset in cols:
                row = start_row + row_offset
                col = start_col + col_offset
                self.pattern_42_cells.add((row, col))
                cell = self.grid[row][col]
                cell.visited = True

        self.has_42_pattern = True

    def is_42_cell(self, row: int, col: int) -> bool:
        """Check if a cell is part of the 42 pattern.

        Parameters
        ----------
        row : int
            Row index.
        col : int
            Column index.

        Returns
        -------
        bool
            True if the cell is part of the 42 pattern.
        """
        return (row, col) in self.pattern_42_cells

    def get_cell(self, cell: Any) -> Cell:
        """Retrieve a cell by coordinate.

        Parameters
        ----------
        cell : tuple[int, int]
            Coordinate as (row, column).

        Returns
        -------
        Cell
            The cell at the given coordinate.
        """
        x: int = cell[0]
        y: int = cell[1]
        return self.grid[x][y]

    def get_neighbors_visited(
            self, cell: Tuple[int, int]) -> List[Tuple[int, int]]:
        """List visited neighbor coordinates (excluding 42 pattern cells).

        Parameters
        ----------
        cell : tuple[int, int]
            Coordinate as (row, column).

        Returns
        -------
        list[tuple[int, int]]
            Neighbor coordinates that have been visited (excluding 42 cells).
        """
        x: int = cell[0]
        y: int = cell[1]
        neighbors = []
        if x - 1 >= 0 and self.grid[x-1][y].visited:
            if not self.is_42_cell(x - 1, y):
                neighbors.append((x - 1, y))

        if x + 1 < self.height and self.grid[x+1][y].visited:
            if not self.is_42_cell(x + 1, y):
                neighbors.append((x + 1, y))

        if y - 1 >= 0 and self.grid[x][y-1].visited:
            if not self.is_42_cell(x, y - 1):
                neighbors.append((x, y - 1))

        if y + 1 < self.width and self.grid[x][y+1].visited:
            if not self.is_42_cell(x, y + 1):
                neighbors.append((x, y + 1))
        return neighbors

    def get_nieghbors(self, cell: Any) -> List[Tuple[int, int]]:
        """List unvisited neighbor coordinates.

        Parameters
        ----------
        cell : tuple[int, int]
            Coordinate as (row, column).

        Returns
        -------
        list[tuple[int, int]]
            Neighbor coordinates that are unvisited.
        """
        x: int = cell[0]
        y: int = cell[1]
        neighbors = []
        if x - 1 >= 0 and not self.grid[x-1][y].visited:
            neighbors.append((x - 1, y))

        if x + 1 < self.height and not self.grid[x+1][y].visited:
            neighbors.append((x + 1, y))

        if y - 1 >= 0 and not self.grid[x][y-1].visited:
            neighbors.append((x, y - 1))

        if y + 1 < self.width and not self.grid[x][y+1].visited:
            neighbors.append((x, y + 1))
        return neighbors

    def remove_walls(self, cell_1: Any, cell_2: Any) -> None:
        """Remove walls between two adjacent cells.

        Parameters
        ----------
        cell_1 : tuple[int, int] or None
            First cell coordinate; ignored if ``None``.
        cell_2 : tuple[int, int]
            Second cell coordinate adjacent to ``cell_1``.

        Returns
        -------
        None
            This method returns ``None``.

        Notes
        -----
        Walls are not removed if either cell is part of the 42 pattern.
        """
        if cell_1 is None:
            return
        x1, y1 = cell_1
        x2, y2 = cell_2
        if self.is_42_cell(x1, y1) or self.is_42_cell(x2, y2):
            return
        if x1 == x2 and y1 < y2:
            self.grid[x1][y1].east = False
            self.grid[x2][y2].west = False
        elif x1 == x2 and y1 > y2:
            self.grid[x1][y1].west = False
            self.grid[x2][y2].east = False
        elif y1 == y2 and x1 < x2:
            self.grid[x1][y1].south = False
            self.grid[x2][y2].north = False
        elif y1 == y2 and x1 > x2:
            self.grid[x1][y1].north = False
            self.grid[x2][y2].south = False
