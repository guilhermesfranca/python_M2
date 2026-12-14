import random
import time
from typing import Any, Tuple

from mlx import Mlx

from parse_config import MazeConfig, export_maze
from maze_gen import MazeGen


class MazeVisualizer:
    """Renders the maze using MLX lib."""
    def __init__(self, config: MazeConfig) -> None:
        """Initializes the maze visualizer with the given configuration."""
        self.config: MazeConfig = config

        self.generator: MazeGen = MazeGen(
            config.width, config.height, config.seed)

        self.cells = self.generator.generate(
            config.perfect, config.entry, config.exit_cell)

        self.resolution: list[Tuple[int, int]] = self.generator.resolution(
            config.entry, config.exit_cell)

        # Default colors
        self.wall_color = bytes([0x6E, 0x57, 0x3C, 0xFF])
        self.ft_color = bytes([0xFF, 0x00, 0x00, 0xFF])
        self.path_color = bytes([0x00, 0xD7, 0xFF, 0xFF])
        self.entry_color = bytes([0x50, 0xC8, 0x78, 0xFF])
        self.exit_color = bytes([0x50, 0x53, 0xEF, 0xFF])

        # MLX image state variables
        self.data: Any
        self.sl: Any
        self.size: int = 20
        self.w_pixels: int = self.config.width * self.size
        self.h_pixels: int = self.config.height * self.size

    def draw_bg_maze(self) -> None:
        """Stretch image over the entire maze."""

        bpp = self.mazebg_bpp // 8

        for y in range(self.h_pixels):
            src_y = y * self.mazebg_height // self.h_pixels
            for x in range(self.w_pixels):
                src_x = x * self.mazebg_width // self.w_pixels

                src_offset = (
                    src_y * self.mazebg_sl + src_x * bpp)

                dst_offset = (
                    (0 + y) * self.sl + (0 + x) * 4)

                self.data[dst_offset:dst_offset + 4] = (
                    self.mazebg_data[src_offset:src_offset + 4])

    def draw_rect(self, x_start: int, y_start: int,
                  w: int, h: int, color: bytes) -> None:
        """Draws inside a maze cell
           Receives w and h to define how many pixels to color (wall).
        """
        for y in range(y_start, y_start + h):
            for x in range(x_start, x_start + w):
                offset = (y * self.sl) + (x * 4)
                self.data[offset:offset + 4] = color

    def _draw_maze(self, size: int) -> None:
        """Draws the maze onto the buffer."""
        # Draw maze background
        self.draw_bg_maze()

        # draw the maze on the image
        for grid_x_y, dir in self.cells.items():
            x_start = grid_x_y[0] * size
            y_start = grid_x_y[1] * size

            # Completely enclosed cell (e.g., part of the "42" logo).
            if all(dir[i] for i in ["N", "S", "E", "W"]):
                self.draw_rect(
                    x_start + 2, y_start + 2,
                    size - 4, size - 4, self.ft_color)

            # Entry
            if self.config.entry == grid_x_y:
                self.draw_rect(
                    x_start + 3, y_start + 3,
                    size - 7, size - 7, self.entry_color)

            # Exit
            if self.config.exit_cell == grid_x_y:
                self.draw_rect(
                    x_start + 3, y_start + 3,
                    size - 7, size - 7, self.exit_color)

            # Walls
            if dir["N"]:
                self.draw_rect(
                    x_start, y_start, size, 2,
                    self.wall_color)
            if dir["S"]:
                self.draw_rect(
                    x_start, y_start + size - 2, size, 2,
                    self.wall_color)
            if dir["E"]:
                self.draw_rect(
                    x_start + size - 2, y_start, 2, size,
                    self.wall_color)
            if dir["W"]:
                self.draw_rect(
                    x_start, y_start, 2, size,
                    self.wall_color)

    def _path_draw(self, result: list[Tuple[int, int]]) -> None:
        """Draw the path in the maze."""
        x, y = result[0]
        x = x * self.size + self.size // 2
        y = y * self.size + self.size // 2
        self.draw_rect(x, y, 1, 1, self.path_color)
        for next_x, next_y in result[1:]:
            next_x = next_x * self.size + self.size // 2
            next_y = next_y * self.size + self.size // 2
            self.draw_rect(
                min(x, next_x), min(y, next_y),
                abs(next_x - x) + 1, abs(next_y - y) + 1,
                self.path_color)
            x, y = next_x, next_y
        x, y = result[0]
        x = x * self.size + self.size // 2 - 1
        y = y * self.size + self.size // 2 - 1
        self.draw_rect(x, y, 1, 1, self.path_color)
        for next_x, next_y in result[1:]:
            next_x = next_x * self.size + self.size // 2 - 1
            next_y = next_y * self.size + self.size // 2 - 1
            self.draw_rect(
                min(x, next_x), min(y, next_y),
                abs(next_x - x) + 1, abs(next_y - y) + 1,
                self.path_color)
            x, y = next_x, next_y

    def make(self) -> None:
        """Create the maze visualization."""
        def _put_images(self: Any) -> None:
            """Display the maze image in the window"""
            self.mlx.mlx_put_image_to_window(
                self.mlx_ptr, self.win_ptr, self.img_ptr,
                start_width, start_height - 20)

        # break window loop
        def _close_window(param: Any = None) -> None:
            self.mlx.mlx_loop_exit(self.mlx_ptr)

        self.fleg_path: bool = False

        def _on_key(key: Any, param: Any) -> None:
            """Handle key events."""
            # ESC
            if key == 65307:
                _close_window()
                return

            if key == 32:
                # Regenerate the maze cells
                self.cells = self.generator.generate(
                    self.config.perfect, self.config.entry,
                    self.config.exit_cell)
                self.resolution = self.generator.resolution(
                    self.config.entry, self.config.exit_cell)
                export_maze(self.cells, self.config, self.resolution)

                # Draw into the new buffer.
                self._draw_maze(self.size)
                self.fleg_path = False

                # Print to the screen
                _put_images(self)

            if key == 99 or key == 67:
                # Change wall colors pressing "C"
                self.wall_color = bytes([
                    random.randint(80, 255),
                    random.randint(80, 255),
                    random.randint(80, 255),
                    0xFF])

                # Draw into the new buffer
                self._draw_maze(self.size)
                if self.fleg_path:
                    self._path_draw(self.resolution)

                # Display the new image in the window
                _put_images(self)

            if key == 82 or key == 114:  # R ou r
                # Generate the solution for the current maze
                if not self.fleg_path:
                    self._path_draw(self.resolution)
                    self.fleg_path = True

                    # Display the image in the window with the current image
                    _put_images(self)
                else:
                    self._draw_maze(self.size)
                    _put_images(self)
                    self.fleg_path = False

            if key == 70 or key == 102:
                # Change 42 colors pressing "F"
                self.ft_color = bytes([
                    random.randint(0, 255),
                    random.randint(0, 255),
                    random.randint(0, 255),
                    0xFF])

                # Draw into the new buffer
                self._draw_maze(self.size)
                if self.fleg_path:
                    self._path_draw(self.resolution)

                # Display the new image in the window
                _put_images(self)

        def mymouse(button: Any, x: Any, y: Any, param: Any) -> None:
            """Receives the mouse click coordinates and executes
               the corresponding _on_key function.
            """
            if button != 1:
                return
            e_y = 970 <= y <= 1008

            # Regenerate
            if 373 <= x <= 595 and e_y:
                _on_key(32, None)

            # Change Mazecolor
            elif 608 <= x <= 870 and e_y:
                _on_key(99, None)

            # Solve maze
            elif 882 <= x <= 1072 and e_y:
                _on_key(114, None)

            # Change 42 color
            elif 1085 <= x <= 1323 and e_y:
                _on_key(70, None)

            # Exit Maze
            elif 1338 <= x <= 1513 and e_y:
                _on_key(65307, None)

        self.mlx = Mlx()
        self.mlx_ptr = self.mlx.mlx_init()
        status, w_screen, h_screen = self.mlx.mlx_get_screen_size(self.mlx_ptr)
        self.win_ptr = self.mlx.mlx_new_window(
            self.mlx_ptr, w_screen, h_screen, "a-maze-ing")

        # The image is displayed on the screen starting at these coordinates
        start_width = (w_screen // 2) - (self.w_pixels // 2)
        start_height = (h_screen // 2) - (self.h_pixels // 2) - 40

        self.mazebg_img_ptr, self.mazebg_width, self.mazebg_height = (
            self.mlx.mlx_xpm_file_to_image(self.mlx_ptr, "assets/dark.xpm"))

        self.mazebg_data, self.mazebg_bpp, self.mazebg_sl, mazebg_fmt = (
            self.mlx.mlx_get_data_addr(self.mazebg_img_ptr))

        # small loading animation
        for i in range(4):
            self.mlx.mlx_clear_window(self.mlx_ptr, self.win_ptr)

            self.mlx.mlx_string_put(
                self.mlx_ptr, self.win_ptr,
                900, 500, 0xFFFFFF, "Loading" + "." * (i + 1))

            time.sleep(0.5)

        # Load blue background directly, without resizing
        self.bg_img_ptr, bg_width, bg_height = (
            self.mlx.mlx_xpm_file_to_image(
                self.mlx_ptr, "assets/blue.xpm"))

        # Display original image
        self.mlx.mlx_put_image_to_window(
            self.mlx_ptr, self.win_ptr, self.bg_img_ptr, 0, 0)

        # Enable keyboard input
        self.mlx.mlx_key_hook(self.win_ptr, _on_key, None)

        # X button in the top corner of the window
        self.mlx.mlx_hook(self.win_ptr, 33, 0, _close_window, None)

        # enacle mouse
        self.mlx.mlx_mouse_hook(self.win_ptr, mymouse, None)

        # generate the image the first time
        self.img_ptr = self.mlx.mlx_new_image(
            self.mlx_ptr, self.w_pixels, self.h_pixels)
        self.data, bpp, self.sl, fmt = self.mlx.mlx_get_data_addr(self.img_ptr)

        # desenha o labirinto pela primeira vez
        self._draw_maze(self.size)
        export_maze(self.cells, self.config, self.resolution)

        # put image on the window
        _put_images(self)

        self.mlx.mlx_loop(self.mlx_ptr)

        # Clean up after the loop has stopped
        self.mlx.mlx_destroy_image(self.mlx_ptr, self.img_ptr)
        self.mlx.mlx_destroy_image(self.mlx_ptr, self.mazebg_img_ptr)
        self.mlx.mlx_destroy_image(self.mlx_ptr, self.bg_img_ptr)
        self.mlx.mlx_destroy_window(self.mlx_ptr, self.win_ptr)
        self.mlx.mlx_release(self.mlx_ptr)
