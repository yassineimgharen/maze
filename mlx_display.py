#!/usr/bin/env python3
"""
MLX Display module for rendering mazes graphically.
"""
from typing import Any, List, Tuple
import time
from mlx import Mlx
from mazegen.config import Config
from mazegen.grid import MazeGrid
from mazegen.generator import MazeGenerator
from mazegen.solver import MazeSolver

CELL_SIZE: int = 80
MIN_CELL_SIZE: int = 10
SCREEN_MARGIN: float = 0.9

COLOR_BACKGROUND: int = 0xFF000000
COLOR_WALL: int = 0xFFFFFFFF
COLOR_ENTRY: int = 0xFF00AA00
COLOR_EXIT: int = 0xFFFF0000
COLOR_PATH: int = 0xFFFFFF00
COLOR_PLAYER: int = 0xFFFFFFFF
COLOR_42: int = 0xFF00BFFF

WALL_COLORS: List[int] = [
    0xFFFFFFFF,
    0xFFFF0000,
    0xFF00FF00,
    0xFF0000FF,
    0xFFFF00FF,
    0xFF00FFFF,
    0xFFFFA500,
]

ANIMATION_DELAY: float = 0.1


class MazeRenderer:
    """Render a `MazeGrid` in an MLX window with animation and input handling.

    Attributes
    ----------
    mlx : Mlx
        MLX context for window and image operations.
    mlx_ptr : Any
        Pointer to the MLX instance.
    win_ptr : Any
        Pointer to the MLX window.
    img_ptr : Any
        Pointer to the MLX image buffer.
    img_data : Any
        Raw image byte buffer for drawing pixels.
    img_sl : int
        Image scanline length in bytes.
    maze : MazeGrid
        Maze grid being rendered.
    path : str
        Solution path encoded as a string of directions.
    config : Config
        Rendering and generation configuration values.
    cell_size : int
        Pixel size for each maze cell.
    win_width : int
        Window width in pixels.
    win_height : int
        Window height in pixels.
    show_path : bool
        Whether to draw the solution path overlay.
    player_row : int
        Current player row position.
    player_col : int
        Current player column position.
    won : bool
        True once the player reaches the exit.
    animating_generation : bool
        True while row-by-row reveal animation is running.
    animation_delay : float
        Delay between animation frames in seconds.
    reveal_row : int
        Current row index reached in the reveal animation.
    last_frame_time : float
        Timestamp of the last animation frame.
    """

    def __init__(
            self,
            maze: MazeGrid,
            path: str,
            config: Config,
            cell_size: int = CELL_SIZE
            ) -> None:
        """Initialize the maze renderer.

        Parameters
        ----------
        maze : MazeGrid
            Maze grid to render.
        path : str
            Solution path as a string of directions (N/S/E/W).
        config : Config
            Configuration object containing maze settings.
        cell_size : int, optional
            Preferred cell size in pixels; adjusted to fit the screen.
            Defaults to ``CELL_SIZE``.

        Returns
        -------
        None
            This constructor returns ``None``.
        """
        self.mlx: Mlx = Mlx()
        self.mlx_ptr: Any = None
        self.win_ptr: Any = None
        self.img_ptr: Any = None
        self.img_data: Any = None
        self.img_sl: int = 0
        self.maze: MazeGrid = maze
        self.path: str = path
        self.config: Config = config
        self.cell_size: int = self._calculate_cell_size(maze, cell_size)
        self.win_width: int = maze.width * self.cell_size + 1
        self.win_height: int = maze.height * self.cell_size + 1
        self.show_path: bool = True
        self.player_row: int = maze.start[0]
        self.player_col: int = maze.start[1]
        self.won: bool = False
        self.animating_generation: bool = False
        self.animation_delay: float = ANIMATION_DELAY
        self.reveal_row: int = 0
        self.last_frame_time: float = 0.0
        self.wall_color_index: int = 0
        self.wall_color: int = WALL_COLORS[0]

    def _calculate_cell_size(self, maze: MazeGrid, default_size: int) -> int:
        """Calculate the optimal cell size to fit the maze on screen.

        Parameters
        ----------
        maze : MazeGrid
            Maze grid to size for.
        default_size : int
            Preferred cell size if screen dimensions allow.

        Returns
        -------
        int
            Cell size in pixels, bounded between
            ``MIN_CELL_SIZE`` and ``default_size``.
        """
        temp_mlx = Mlx()
        temp_ptr = temp_mlx.mlx_init()
        if temp_ptr is None:
            return default_size
        try:
            _, screen_width, screen_height = temp_mlx.mlx_get_screen_size(
                temp_ptr)
            max_width = int(screen_width * SCREEN_MARGIN)
            max_height = int(screen_height * SCREEN_MARGIN)
            cell_width = max_width // maze.width
            cell_height = max_height // maze.height
            cell_size = min(cell_width, cell_height, default_size)
            return max(cell_size, MIN_CELL_SIZE)
        finally:
            temp_mlx.mlx_release(temp_ptr)

    def _put_pixel(self, x: int, y: int, color: int) -> None:
        """Draw a single pixel to the image buffer.

        Parameters
        ----------
        x : int
            X coordinate of the pixel.
        y : int
            Y coordinate of the pixel.
        color : int
            32-bit ARGB color value.

        Returns
        -------
        None
            This method returns ``None``.
        """
        if 0 <= x < self.win_width and 0 <= y < self.win_height:
            offset = y * self.img_sl + x * 4
            if offset + 4 <= len(self.img_data):
                self.img_data[offset:offset+4] = color.to_bytes(4, 'little')

    def _draw_filled_rect(
            self, x: int, y: int, width: int, height: int, color: int) -> None:
        """Draw a filled rectangle to the image buffer.

        Parameters
        ----------
        x : int
            X coordinate of the top-left corner.
        y : int
            Y coordinate of the top-left corner.
        width : int
            Width of the rectangle in pixels.
        height : int
            Height of the rectangle in pixels.
        color : int
            32-bit ARGB color value.

        Returns
        -------
        None
            This method returns ``None``.
        """
        for j in range(height):
            for i in range(width):
                self._put_pixel(x + i, y + j, color)

    def _draw_cell_walls(self, row: int, col: int) -> None:
        """Draw the walls of a specific cell.

        Parameters
        ----------
        row : int
            Row index of the cell in the maze grid.
        col : int
            Column index of the cell in the maze grid.

        Returns
        -------
        None
            This method returns ``None``.
        """
        cell = self.maze.grid[row][col]
        px = col * self.cell_size
        py = row * self.cell_size
        if cell.north:
            for i in range(self.cell_size + 1):
                self._put_pixel(px + i, py, self.wall_color)
        if cell.west:
            for i in range(self.cell_size + 1):
                self._put_pixel(px, py + i, self.wall_color)
        if cell.east:
            for i in range(self.cell_size + 1):
                self._put_pixel(px + self.cell_size, py + i, self.wall_color)
        if cell.south:
            for i in range(self.cell_size + 1):
                self._put_pixel(px + i, py + self.cell_size, self.wall_color)

    def _draw_maze(self) -> None:
        """Draw the complete maze by rendering all cell walls.

        Returns
        -------
        None
            This method returns ``None``.
        """
        for row in range(self.maze.height):
            for col in range(self.maze.width):
                self._draw_cell_walls(row, col)

    def _draw_special_cells(self) -> None:
        """Draw the entry and exit cells with distinct colors.

        Notes
        -----
        Entry uses ``COLOR_ENTRY`` (green) and exit uses ``COLOR_EXIT`` (red).

        Returns
        -------
        None
            This method returns ``None``.
        """
        entry_row, entry_col = self.maze.start
        entry_px = entry_col * self.cell_size + 4
        entry_py = entry_row * self.cell_size + 4
        self._draw_filled_rect(
            entry_px, entry_py,
            self.cell_size - 7, self.cell_size - 7, COLOR_ENTRY)
        exit_row, exit_col = self.maze.end
        exit_px = exit_col * self.cell_size + 2
        exit_py = exit_row * self.cell_size + 2
        self._draw_filled_rect(
            exit_px, exit_py,
            self.cell_size - 3,
            self.cell_size - 3, COLOR_EXIT)

    def _draw_42_pattern(self) -> None:
        """Draw the 42 pattern cells with a distinct color.

        Notes
        -----
        Renders the 42 pattern cells in deep sky blue (``COLOR_42``).

        Returns
        -------
        None
            This method returns ``None``.
        """
        if not self.maze.has_42_pattern:
            return
        for (row, col) in self.maze.pattern_42_cells:
            px = col * self.cell_size + 2
            py = row * self.cell_size + 2
            self._draw_filled_rect(
                px, py,
                self.cell_size - 3, self.cell_size - 3, COLOR_42)

    def _draw_player(self) -> None:
        """Draw the player at their current position.

        Notes
        -----
        Renders the player as a white square within the current cell.

        Returns
        -------
        None
            This method returns ``None``.
        """
        px = self.player_col * self.cell_size + 5
        py = self.player_row * self.cell_size + 5
        size = self.cell_size - 9
        self._draw_filled_rect(px, py, size, size, COLOR_PLAYER)

    def _draw_path(self) -> None:
        """Draw the solution path from entry to exit.

        Notes
        -----
        Renders yellow dots along the solution path when ``show_path``
        is ``True`` and no animation is running.

        Returns
        -------
        None
            This method returns ``None``.
        """
        if self.animating_generation or not self.show_path or not self.path:
            return
        row, col = self.maze.start
        path_positions: List[Tuple[int, int]] = [(row, col)]
        for direction in self.path:
            if direction == 'N':
                row -= 1
            elif direction == 'S':
                row += 1
            elif direction == 'E':
                col += 1
            elif direction == 'W':
                col -= 1
            path_positions.append((row, col))
        for pos_row, pos_col in path_positions:
            px = pos_col * self.cell_size + self.cell_size // 2 - 2
            py = pos_row * self.cell_size + self.cell_size // 2 - 2
            self._draw_filled_rect(px, py, 5, 5, COLOR_PATH)

    def _clear_image(self) -> None:
        """Clear the image buffer by filling it with the background color.

        Returns
        -------
        None
            This method returns ``None``.
        """
        for i in range(0, len(self.img_data), 4):
            self.img_data[i:i+4] = COLOR_BACKGROUND.to_bytes(4, 'little')

    def _render_to_window(self, flush: bool = False) -> None:
        """Render the image buffer to the window.

        Parameters
        ----------
        flush : bool, optional
            If ``True``, force a sync flush to update the display immediately.
            Defaults to ``False``.

        Returns
        -------
        None
            This method returns ``None``.
        """
        self.mlx.mlx_put_image_to_window(
            self.mlx_ptr, self.win_ptr, self.img_ptr, 0, 0)
        if flush:
            self.mlx.mlx_sync(self.mlx.SYNC_WIN_FLUSH, self.win_ptr)

    def _redraw(self) -> None:
        """Redraw the entire scene.

        Notes
        -----
        Clears the image buffer and redraws the maze, special cells,
        42 pattern, solution path, and player when not animating.

        Returns
        -------
        None
            This method returns ``None``.
        """
        self._clear_image()
        self._draw_maze()
        self._draw_42_pattern()
        self._draw_special_cells()
        self._draw_path()
        if not self.animating_generation:
            self._draw_player()
        self._render_to_window()

    def _can_move(self, direction: str) -> bool:
        """Check if the player can move in the specified direction.

        Parameters
        ----------
        direction : str
            Direction to check (``'N'``, ``'S'``, ``'E'``, or ``'W'``).

        Returns
        -------
        bool
            ``True`` if the move is
            valid (no wall and within bounds), else ``False``.

        Notes
        -----
        Movement into 42 pattern cells is not allowed.
        """
        cell = self.maze.grid[self.player_row][self.player_col]
        if direction == 'N' and not cell.north and self.player_row > 0:
            if not self.maze.is_42_cell(self.player_row - 1, self.player_col):
                return True
        if (direction == 'S' and not cell.south and
                self.player_row < self.maze.height - 1):
            if not self.maze.is_42_cell(self.player_row + 1, self.player_col):
                return True
        if (direction == 'E' and not cell.east and
                self.player_col < self.maze.width - 1):
            if not self.maze.is_42_cell(self.player_row, self.player_col + 1):
                return True
        if direction == 'W' and not cell.west and self.player_col > 0:
            if not self.maze.is_42_cell(self.player_row, self.player_col - 1):
                return True
        return False

    def _move_player(self, direction: str) -> None:
        """Move the player in the specified direction if possible.

        Parameters
        ----------
        direction : str
            Direction to move (``'N'``, ``'S'``, ``'E'``, or ``'W'``).

        Returns
        -------
        None
            This method returns ``None``.
        """
        if self.won:
            return
        if self.animating_generation:
            return
        if self._can_move(direction):
            if direction == 'N':
                self.player_row -= 1
            elif direction == 'S':
                self.player_row += 1
            elif direction == 'E':
                self.player_col += 1
            elif direction == 'W':
                self.player_col -= 1
            if (self.player_row, self.player_col) == self.maze.end:
                self.won = True
                print("YOU WIN! You reached the exit!")
            self._redraw()

    def _reset_player(self) -> None:
        """Reset the player to the starting position.

        Notes
        -----
        Moves the player back to the maze entry and clears the win state;
        blocked during animation.

        Returns
        -------
        None
            This method returns ``None``.
        """
        if self.animating_generation:
            return
        self.player_row = self.maze.start[0]
        self.player_col = self.maze.start[1]
        self.won = False
        self._redraw()

    def _change_wall_color(self) -> None:
        """Cycle to the next wall color.

        Notes
        -----
        Changes the wall color to the next color in the WALL_COLORS list
        and redraws the maze.

        Returns
        -------
        None
            This method returns ``None``.
        """
        if self.animating_generation:
            return
        self.wall_color_index = (self.wall_color_index + 1) % len(WALL_COLORS)
        self.wall_color = WALL_COLORS[self.wall_color_index]
        self._redraw()

    def _on_loop(self, param: Any) -> None:
        """Main loop callback for handling animations.

        Parameters
        ----------
        param : Any
            Unused callback parameter (required by MLX).

        Returns
        -------
        None
            This method returns ``None``.
        """
        if not self.animating_generation:
            return
        current_time = time.time()
        if current_time - self.last_frame_time < self.animation_delay:
            return
        self.last_frame_time = current_time

        if self.reveal_row < self.maze.height:
            self._clear_image()
            for row in range(self.reveal_row + 1):
                for col in range(self.maze.width):
                    self._draw_cell_walls(row, col)
            self._draw_42_pattern()
            self._draw_special_cells()
            self.mlx.mlx_put_image_to_window(
                self.mlx_ptr, self.win_ptr, self.img_ptr, 0, 0)
            self.mlx.mlx_sync(
                self.mlx_ptr, self.mlx.SYNC_WIN_FLUSH, self.win_ptr)
            self.reveal_row += 1
        else:
            self.animating_generation = False
            self._redraw()

    def _regenerate_maze(self) -> None:
        """Generate a new random maze and start reveal animation.

        Notes
        -----
        Generates a new maze with a random seed, solves it, resets the player,
        and starts reveal animation.

        Returns
        -------
        None
            This method returns ``None``.
        """
        if self.animating_generation:
            return
        import random
        self.config.seed = random.randint(1, 100000)
        self.maze = MazeGenerator(self.config).generate()
        self.path = MazeSolver.solve_maze(self.maze)
        self.player_row = self.maze.start[0]
        self.player_col = self.maze.start[1]
        self.won = False
        self.reveal_row = 0
        self.last_frame_time = 0.0
        self.animating_generation = True

    def _on_key_press(self, keycode: int, param: Any) -> None:
        """Handle keyboard input.

        Parameters
        ----------
        keycode : int
            X11 keycode of the pressed key.
        param : Any
            Unused callback parameter (required by MLX).

        Notes
        -----
        ESC/Q close window; P toggles path; arrows/WASD move;
        G regenerates; R resets player.

        Returns
        -------
        None
            This method returns ``None``.
        """
        if keycode == 65307:
            self._close_window(param)
        elif keycode == 112:
            self.show_path = not self.show_path
            self._redraw()
        elif keycode == 113:
            self._close_window(param)
        elif keycode == 65362:
            self._move_player('N')
        elif keycode == 65364:
            self._move_player('S')
        elif keycode == 65363:
            self._move_player('E')
        elif keycode == 65361:
            self._move_player('W')
        elif keycode == 119:
            self._move_player('N')
        elif keycode == 115:
            self._move_player('S')
        elif keycode == 100:
            self._move_player('E')
        elif keycode == 97:
            self._move_player('W')
        elif keycode == 103:
            self._regenerate_maze()
        elif keycode == 114:
            self._reset_player()
        elif keycode == 99:
            self._change_wall_color()

    def _on_close(self, param: Any) -> None:
        """Handle window close event.

        Parameters
        ----------
        param : Any
            Unused callback parameter (required by MLX).

        Returns
        -------
        None
            This method returns ``None``.
        """
        self._close_window(param)

    def _close_window(self, param: Any) -> None:
        """Close the window and exit the MLX loop.

        Parameters
        ----------
        param : Any
            Unused parameter.

        Returns
        -------
        None
            This method returns ``None``.
        """
        self.mlx.mlx_loop_exit(self.mlx_ptr)

    def run(self) -> None:
        """Initialize the display and start the main event loop.

        Notes
        -----
        Sets up the MLX window, image buffer, and event hooks,
        then enters the main loop. Handles cleanup on exit or error.

        Returns
        -------
        None
            This method returns ``None``.

        Raises
        ------
        RuntimeError
            If MLX initialization, window creation, or image creation fails.
        """
        try:
            self.mlx_ptr = self.mlx.mlx_init()
            if self.mlx_ptr is None:
                raise RuntimeError("Failed to initialize MLX")
            self.win_ptr = self.mlx.mlx_new_window(
                self.mlx_ptr, self.win_width, self.win_height, "A-Maze-ing")
            if self.win_ptr is None:
                raise RuntimeError("Failed to create window")
            self.img_ptr = self.mlx.mlx_new_image(
                self.mlx_ptr, self.win_width, self.win_height)
            if self.img_ptr is None:
                raise RuntimeError("Failed to create image")
            self.img_data, _, self.img_sl, _ = self.mlx.mlx_get_data_addr(
                self.img_ptr)
            self._start_initial_animation()
            self.mlx.mlx_key_hook(self.win_ptr, self._on_key_press, None)
            self.mlx.mlx_hook(self.win_ptr, 33, 0, self._on_close, None)
            self.mlx.mlx_loop_hook(self.mlx_ptr, self._on_loop, None)
            self.mlx.mlx_loop(self.mlx_ptr)
        except RuntimeError as e:
            print(f"Display error: {e}")
        finally:
            if self.img_ptr is not None:
                self.mlx.mlx_destroy_image(self.mlx_ptr, self.img_ptr)
            if self.win_ptr is not None:
                self.mlx.mlx_destroy_window(self.mlx_ptr, self.win_ptr)
            if self.mlx_ptr is not None:
                self.mlx.mlx_release(self.mlx_ptr)

    def _start_initial_animation(self) -> None:
        """Start the initial row-by-row reveal animation.

        Notes
        -----
        Initializes animation state to reveal
        the maze one row at a time from top to bottom.

        Returns
        -------
        None
            This method returns ``None``.
        """
        self.reveal_row = 0
        self.last_frame_time = 0.0
        self.animating_generation = True


def display_maze(maze: MazeGrid, path: str, config: Config) -> None:
    """Display a maze in a graphical window.

    Parameters
    ----------
    maze : MazeGrid
        Maze grid to display.
    path : str
        Solution path as a string of directions (N/S/E/W).
    config : Config
        Configuration object containing maze settings.

    Returns
    -------
    None
        This function returns ``None``.
    """
    renderer = MazeRenderer(maze, path, config)
    renderer.run()
