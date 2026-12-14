import sys
from maze_visu import MazeVisualizer
from maze_gen import MazeError
from parse_config import parse_config, ConfigError


def main() -> None:
    """Parse the command line and start the application"""
    if len(sys.argv) != 2:
        print("Uso correto: python3 a_maze_ing.py config.txt")
        sys.exit(1)
    try:
        config = parse_config(sys.argv[1])
        if config.width < 9 or config.height < 7:
            print("[INFO] Maze too small to display 42 logo")
        visualizer = MazeVisualizer(config)
    except MazeError as error:
        sys.exit(f"[MAZE_ERROR]: {error}")
    except ConfigError as error:
        sys.exit(f"[CONFIG_ERROR]: {error}")

    visualizer.make()


if __name__ == "__main__":
    main()
