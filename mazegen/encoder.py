#!/usr/bin/env python3
from mazegen.grid import MazeGrid


class OutputEncoder:
    """Encode a `MazeGrid` into a hexadecimal text representation.

    Attributes
    ----------
    None
        This utility class stores no instance attributes.

    Notes
    -----
    Use ``write`` to persist the maze layout and solution path to a text file.
    """
    @staticmethod
    def write(maze: MazeGrid, path: str, output_file: str) -> None:
        """Write an encoded maze and solution path to disk.

        Parameters
        ----------
        maze : MazeGrid
            Maze grid containing cell walls and metadata.
        path : str
            String-encoded solution path to append after maze data.
        output_file : str
            Destination file path to write the encoded maze.

        Returns
        -------
        None
            This method returns ``None``.
        """
        with open(output_file, 'w') as f:
            for y in range(maze.height):
                row = ''
                for x in range(maze.width):
                    number = 0
                    cell = maze.get_cell((y, x))
                    if cell.north:
                        number = number | 1
                    if cell.east:
                        number = number | 2
                    if cell.south:
                        number = number | 4
                    if cell.west:
                        number = number | 8
                    row += hex(number)[2:].upper()
                f.write(row + '\n')
            f.write('\n')
            f.write(f"{maze.start[0]},{maze.start[1]}\n")
            f.write(f"{maze.end[0]},{maze.end[1]}\n")
            f.write(path)
