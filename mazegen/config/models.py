#!/usr/bin/env python3

from typing import Tuple, Optional


class Config:
    """
        Configuration parameters for maze generation.

        This class encapsulates all the configuration settings required for
        generating a maze, including dimensions, entry/exit points, output
        settings, and algorithm selection.

        Parameters
        ----------
        width : int
            The width of the maze (number of columns). Must be positive.
        height : int
            The height of the maze (number of rows). Must be positive.
        entry :  tuple of (int, int)
            The entry point coordinates as (row, col). Must be a valid cell
            position on the maze border.
        exit : tuple of (int, int)
            The exit point coordinates as (row, col). Must be a valid cell
            position on the maze border.
        output_file : str
            Path to the output file where the generated maze will be saved.
            Supported formats depend
            on the file extension (e.g., . json, .txt).
        perfect : bool
            If True, generates a perfect maze (exactly one path between any
            two cells). If False, may include loops or multiple paths.
        seed : int, optional
            Random seed for reproducible maze generation. If None, a random
            seed will be used.  Default is None.
        algorithm : str, optional
            Name of the maze generation algorithm to use. Options include:
            'dfs', 'prims', 'binary-tree', 'sidewinder'.  If None, defaults
            to 'dfs'.  Default is None.
        display_mode : str, optional
            Display mode for maze visualization. Options may include:  'ascii',
            'unicode', 'graphical'.  If None, uses default mode. Default
            is None.

        Attributes
        ----------
        width : int
            The width of the maze.
        height : int
            The height of the maze.
        entry : tuple of (int, int)
            The entry point coordinates.
        exit :  tuple of (int, int)
            The exit point coordinates.
        output_file : str
            Path to the output file.
        perfect : bool
            Whether to generate a perfect maze.
        seed : int or None
            Random seed for reproducibility.
        algorithm : str or None
            Maze generation algorithm name.
        display_mode : str or None
            Display mode for visualization.

        Examples
        --------
        Create a basic configuration for a 10x10 maze:

        >>> config = Config(
        ...     width=10,
        ...     height=10,
        ...     entry=(0, 0),
        ...     exit=(9, 9),
        ...     output_file="maze.json",
        ...     perfect=True
        ... )

        Create a configuration with custom algorithm and seed:

        >>> config = Config(
        ...     width=20,
        ...     height=15,
        ...     entry=(0, 0),
        ...     exit=(14, 19),
        ...     output_file="maze.json",
        ...     perfect=True,
        ...     seed=42,
        ...     algorithm="prims"
        ... )

        Notes
        -----
        - Entry and exit points must be on the border of the maze.
        - For a perfect maze (perfect=True), there is exactly one path between
        any two cells, with no loops or isolated regions.
        - Setting a seed value ensures reproducible maze generation, useful for
        testing and debugging.

        See Also
        --------
        MazeGenerator : Main class for generating mazes using
        this configuration.
        MazeGrid : Grid structure representing the maze.
        """
    def __init__(
            self,
            width: int,
            height: int,
            entry: Tuple[int, int],
            exit: Tuple[int, int],
            output_file: str,
            perfect: bool,
            seed: Optional[int] = None,
            algorithm: Optional[str] = None,
            display_mode: Optional[str] = None

    ) -> None:
        """
        Initialize maze configuration.

        Parameters
        ----------
        width : int
            Maze width.
        height : int
            Maze height.
        entry : tuple of (int, int)
            Entry point (row, col).
        exit : tuple of (int, int)
            Exit point (row, col).
        output_file : str
            Output file path.
        perfect : bool
            Generate perfect maze.
        seed : int, optional
            Random seed, by default None.
        algorithm :  str, optional
            Algorithm name, by default None.
        display_mode : str, optional
            Display mode, by default None.
        """
        self.width = width
        self.height = height
        self.entry = entry
        self.exit = exit
        self.output_file = output_file
        self. perfect = perfect
        self.seed = seed
        self.algorithm = algorithm
        self.display_mode = display_mode
