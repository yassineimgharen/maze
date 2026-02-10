#!/usr/bin/env python3
"""
Mazegen - Maze Generation Library

A flexible library for generating mazes using various algorithms.
"""

__version__ = "1.0.0"

from .generator import MazeGenerator
from .data_structures import Stack
from .grid import (
    MazeGrid,
    PATTERN_42,
    PATTERN_42_HEIGHT,
    PATTERN_42_WIDTH,
    MIN_MAZE_HEIGHT_FOR_42,
    MIN_MAZE_WIDTH_FOR_42,
)
from .cell import Cell
from .encoder import OutputEncoder
from .solver import MazeSolver
from .config.config_parser import ConfigParser
from .config.exceptions import ConfigError
from .config.models import Config

__all__ = [
    "MazeGenerator",
    "Stack",
    "MazeGrid",
    "Cell",
    "OutputEncoder",
    "MazeSolver",
    "ConfigParser",
    "ConfigError",
    "Config",
    "PATTERN_42",
    "PATTERN_42_HEIGHT",
    "PATTERN_42_WIDTH",
    "MIN_MAZE_HEIGHT_FOR_42",
    "MIN_MAZE_WIDTH_FOR_42",
]
