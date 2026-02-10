#!/usr/bin/env python3

class Cell:
    """Maze cell with wall flags and visited marker.

    Attributes
    ----------
    north : bool
        True if the north wall is intact.
    south : bool
        True if the south wall is intact.
    east : bool
        True if the east wall is intact.
    west : bool
        True if the west wall is intact.
    visited : bool
        True if the cell has been visited.
    """

    def __init__(self) -> None:
        """Initialize a cell with default wall and visit state.

        Parameters
        ----------
        None

        Notes
        -----
        Sets all walls (`north`, `south`, `east`, `west`)
        to ``True`` and `visited` to ``False``.
        """
        self.north = True
        self.south = True
        self.east = True
        self.west = True
        self.visited = False
