from typing import Tuple, Dict
from maze_gen import MazeError

MANDATORY_KEYS = {
    "WIDTH",
    "HEIGHT",
    "ENTRY",
    "EXIT",
    "OUTPUT_FILE",
    "PERFECT"
}


class ConfigError(Exception):
    """Raised when the config file is."""

    pass


class MazeConfig:
    """Class that store the variables that will be used
       along the project.
    """

    def __init__(self) -> None:
        """Initialize the variables with default values."""

        self.width: int = 0
        self.height: int = 0
        self.entry: Tuple[int, int] = (0, 0)
        self.exit_cell: Tuple[int, int] = (0, 0)
        self.output_file: str = "maze.txt"
        self.perfect: bool = True
        self.seed: int | None = None


def _parse_coordinates(value: str, key: str) -> Tuple[int, int]:
    """Check if the coordinates are tuples and parse it."""

    if value.startswith("(") or value.endswith(")"):
        if not value.startswith("(") or not value.endswith(")"):
            raise ValueError(f"{key} must use matching parentheses")
        value = value[1:-1]

    values = value.split(",")
    if len(values) != 2:
        raise ValueError(f"{key} must contain exactly two integers")
    return int(values[0]), int(values[1])


def parse_config(filename: str) -> MazeConfig:
    """Format the config file and transform in usable values."""

    config = MazeConfig()
    found_keys: set[str] = set()
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            for line in file:
                line = line.strip()
                if not line or line.startswith('#'):
                    continue
                if '=' not in line:
                    print(f"[INFO] skipping: {line} has no '=' in the line")
                    continue
                key, value = line.split('=', 1)
                key, value = key.strip().upper(), value.strip()
                if key in MANDATORY_KEYS and not value:
                    raise ConfigError(f"{key} cannot be empty")
                found_keys.add(key)
                if key == "WIDTH":
                    config.width = int(value)
                elif key == "HEIGHT":
                    config.height = int(value)
                elif key == "ENTRY":
                    config.entry = _parse_coordinates(value, key)
                elif key == "EXIT":
                    config.exit_cell = _parse_coordinates(value, key)
                elif key == "OUTPUT_FILE":
                    if not value:
                        raise ValueError("OUTPUT_FILE cannot be empty")
                    config.output_file = value
                elif key == "PERFECT":
                    if value.lower() in ("true", "false"):
                        config.perfect = value.lower() == "true"
                    else:
                        config.perfect = False
                        print(
                            "[INFO] skipping invalid PERFECT value: "
                            f"'{value}', "
                            "setting PERFECT to false"
                        )
                elif key == "SEED":
                    if len(value):
                        config.seed = int(value)
            missing = MANDATORY_KEYS - found_keys
            if missing:
                raise ConfigError(f"Missing keys: {missing}")
            if config.height < 0 or config.width < 0:
                raise ConfigError(
                        "This program does not accept negative numbers.")
            if config.height > 47:
                raise MazeError("Labyrinth too tall for this window"
                                "\nheight max: 47")
            if config.width > 95:
                raise MazeError("A very long labyrinth for this window"
                                "\nwidth max: 95")
    except Exception as e:
        raise ConfigError(f"Error reading the configuration file: {e}")
    return config


def export_maze(cells: Dict[tuple[int, int], dict[str, bool]],
                config: MazeConfig,
                resolution: list[Tuple[int, int]]
                ) -> None:
    """Takes the maze coordinates and resolution path and transform
       in a file containing a hexadecimal representation of the maze,
       entry and exit and the shortest path between them using
       "N", "S", "E", "W".
    """

    try:
        with open(config.output_file, 'w', encoding='utf-8') as file:
            for y in range(config.height):
                row_hex = ""
                for x in range(config.width):
                    bit_n = 1 if cells[(x, y)]["N"] else 0
                    bit_e = 2 if cells[(x, y)]["E"] else 0
                    bit_s = 4 if cells[(x, y)]["S"] else 0
                    bit_w = 8 if cells[(x, y)]["W"] else 0
                    row_hex += format(bit_n + bit_e + bit_s + bit_w, 'x')
                file.write(row_hex + "\n")
            file.write("\n")
            file.write(f"{config.entry[0]},{config.entry[1]}\n")
            file.write(f"{config.exit_cell[0]},{config.exit_cell[1]}\n")
            path: str = ""
            for i in range(len(resolution) - 1):
                current = resolution[i]
                next = resolution[i + 1]
                if current[0] > next[0]:
                    path += "W"
                if current[1] > next[1]:
                    path += "N"
                if current[0] < next[0]:
                    path += "E"
                if current[1] < next[1]:
                    path += "S"
            file.write(path)
            file.write("\n")
    except Exception as e:
        print(f"Erro ao salvar arquivo hexadecimal: {e}")
