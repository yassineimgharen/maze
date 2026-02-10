#!/usr/bin/env python3
import sys
from mazegen.config import ConfigParser, ConfigError
from mazegen import MazeGenerator, OutputEncoder, MazeSolver
import importlib.util


def main() -> None:
    """Entry point for generating, solving, and rendering a maze.

    Parameters
    ----------
    None
        Command-line arguments are read directly from ``sys.argv``.

    Returns
    -------
    None
        This function exits the program on error conditions.
    """
    if sys.prefix == sys.base_prefix:
        print("\nA-Maze-ing STATUS: You're still plugged in\n")

        print("Current Python: ", sys.executable)
        print("Virtual Environment: None detected\n")

        print("WARNING: You're in the global environment!")

        print("To enter the a-maze-ing environment, run:")
        print("\n*** make install ***")
        print("\nThen activate the virtual environment with:")
        print("\n*** source venv/bin/activate ***")
        print("\nThen run this program again.")
        sys.exit(1)

    if importlib.util.find_spec("mlx") is None:
        print("\nA-Maze-ing STATUS: mlx module not found\n")

        print("WARNING: The 'mlx' module is required for rendering.")
        print("To install the required modules, run:")
        print("\npip install ./wheels/mlx-2.2-py3-none-any.whl")
        print("\nThen run this program again.")
        sys.exit(1)
    import mlx_display as Renderer
    if len(sys.argv) != 2:
        print("Error: expected exactly one configuration file,",
              f"got {len(sys.argv)-1}.")
        print(f"Usage: python3 {sys.argv[0]} <config_file>")
        sys.exit(1)
    try:
        parser = ConfigParser(sys.argv[1])
        parser.parse()
        parser.validate()
        config = parser.get_values()
        maze = MazeGenerator(config).generate()
        path = MazeSolver.solve_maze(maze)
        OutputEncoder.write(maze, path, config.output_file)
        Renderer.display_maze(maze, path, config)

    except FileNotFoundError:
        print("Error: configuration file not found", file=sys.stderr)
        sys.exit(1)
    except PermissionError:
        print("Error: permission denied when reading config file",
              file=sys.stderr)
        sys.exit(1)
    except ConfigError as e:
        print(f"Config error: {e}", file=sys.stderr)
        sys.exit(1)
    except ValueError as e:
        print(f"Value error: {e}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Unexpected error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
