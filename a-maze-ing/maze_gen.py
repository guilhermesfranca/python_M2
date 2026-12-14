import random
from collections import deque

DIRECTIONS_GO_BACK = [
    (0, -1, "N", "S"), (0, 1, "S", "N"),
    (-1, 0, "W", "E"), (1, 0, "E", "W")]

DIRECTIONS = {
    "N": (0, -1),
    "S": (0, 1),
    "E": (1, 0),
    "W": (-1, 0)}


class MazeError(Exception):
    """Raised when the requested maze cannot be generated."""

    pass


class MazeGen:
    """Generate mazes and find routes between their cells.
        Pass a seed to make the generated maze repeatable.
    """

    def __init__(
            self, width: int, height: int, seed: int | None = None
            ) -> None:
        self.width: int = width
        self.height: int = height
        self.cells: dict[tuple[int, int], dict[str, bool]] = {}
        self.rng: random.Random = random.Random(seed)
        self.seed: int | None = seed

    def generate(
            self, perfect: bool,
            entry: tuple[int, int],
            exit_cell: tuple[int, int]
            ) -> dict[tuple[int, int], dict[str, bool]]:
        """Generate the maze and return its cell wall data.
           ``perfect=False`` adds extra passages to the maze.
        """

        self.cells = {
            (x, y): {"N": True, "S": True, "E": True, "W": True}
            for y in range(self.height) for x in range(self.width)
        }
        visited = [
            [False for _ in range(self.width)] for _ in range(self.height)
        ]

        def set_42() -> list[tuple[int, int]]:
            """Mark the cells used to draw the 42 pattern."""
            mid_pointx: int = self.width // 2
            midpoint_y: int = self.height // 2
            logo_cells: list[tuple[int, int]] = []
            if self.width % 2:
                start_x, t_x = mid_pointx - 3, mid_pointx + 1
            else:
                start_x, t_x = mid_pointx - 4, mid_pointx + 1
            if self.height % 2:
                start_y, t_y = midpoint_y - 2, midpoint_y - 2
            else:
                start_y, t_y = midpoint_y - 3, midpoint_y - 2
            for i in range(5):
                if i <= 2:
                    logo_cells.append((start_x + 0, start_y + i))
                if i == 2:
                    logo_cells.append((start_x + 1, start_y + i))
                logo_cells.append((start_x + 2, start_y + i))
            for i in range(5):
                if i != 1:
                    logo_cells.append((t_x + 0, t_y + i))
                if i not in [1, 3]:
                    logo_cells.append((t_x + 1, t_y + i))
                if i != 3:
                    logo_cells.append((t_x + 2, t_y + i))
            return logo_cells

        def get_neighbors(x: int, y: int) -> list[tuple[int, int, str, str]]:
            """Return adjacent cells that have not been visited yet."""
            neighbors: list[tuple[int, int, str, str]] = []
            for dx, dy, dir_go, dir_back in DIRECTIONS_GO_BACK:
                nx, ny = x + dx, y + dy
                if 0 <= nx < self.width and 0 <= ny < self.height:
                    if not visited[ny][nx]:
                        neighbors.append((nx, ny, dir_go, dir_back))

            return neighbors

        if entry not in self.cells:
            raise MazeError("Entry is outside the maze")

        if exit_cell not in self.cells:
            raise MazeError("Exit is outside the maze")

        if self.width >= 9 and self.height >= 7:
            self.logo_cells = set_42()
            if entry in self.logo_cells:
                raise MazeError("Entry is inside the 42 logo")
            if exit_cell in self.logo_cells:
                raise MazeError("Exit is inside the 42 logo")

            for bx, by in self.logo_cells:
                visited[by][bx] = True

        start_x, start_y = entry
        visited[start_y][start_x] = True
        stack: list[tuple[int, int]] = [(start_x, start_y)]

        while stack:
            cx, cy = stack[-1]
            neighbors = get_neighbors(cx, cy)

            if neighbors:
                nx, ny, dir_go, dir_back = self.rng.choice(neighbors)
                self.cells[(cx, cy)][dir_go] = False
                self.cells[(nx, ny)][dir_back] = False
                visited[ny][nx] = True
                stack.append((nx, ny))
            else:
                stack.pop()

        for x in range(self.width):
            self.cells[(x, 0)]["N"] = True
            self.cells[(x, self.height - 1)]["S"] = True
        for y in range(self.height):
            self.cells[(0, y)]["W"] = True
            self.cells[(self.width - 1, y)]["E"] = True

        if not perfect:
            self._do_loops_pacman()

        return self.cells

    def _do_loops_pacman(self) -> None:
        """Verify dead-ends and open one wall, to create more paths."""
        dead_end: list[tuple[int, int]] = []
        for cur, walls in self.cells.items():
            if sum(walls[i] for i in DIRECTIONS.keys()) == 3:
                dead_end.append(cur)

        def _get_possibilities(x: int, y: int
                               ) -> list[tuple[int, int, str, str]]:
            """Return closed passages leading to connected neighbours."""
            possibilities: list[tuple[int, int, str, str]] = []
            current: dict[str, bool] = self.cells[(x, y)]

            for dx, dy, dir_go, dir_back in DIRECTIONS_GO_BACK:
                nx, ny = x + dx, y + dy
                if 0 <= nx < self.width and 0 <= ny < self.height:
                    neighbor = self.cells[(nx, ny)]
                    if current[dir_go]:
                        if not all(neighbor[i] for i in DIRECTIONS.keys()):
                            possibilities.append((nx, ny, dir_go, dir_back))

            return possibilities

        for cx, cy in dead_end:
            if sum(self.cells[(cx, cy)][i] for i in DIRECTIONS.keys()) != 3:
                continue

            possibilities = _get_possibilities(cx, cy)

            if possibilities:
                nx, ny, dir_go, dir_back = self.rng.choice(possibilities)
                self.cells[(cx, cy)][dir_go] = False
                self.cells[(nx, ny)][dir_back] = False

    def resolution(
            self,
            entry: tuple[int, int],
            exit: tuple[int, int]
            ) -> list[tuple[int, int]]:
        """Find the shortest route between the entry and exit cells.
            The result is a list of ``(x, y)`` coordinates.
        """

        map: dict[tuple[int, int], dict[str, bool]] = self.cells
        queue: deque[tuple[tuple[int, int], list[tuple[int, int]]]]
        queue = deque([(entry, [entry])])
        visited: set[tuple[int, int]] = {entry}
        while queue:
            actual_pos, actual_path = queue.popleft()
            if actual_pos == exit:
                return actual_path
            x, y = actual_pos
            available_path = map[actual_pos]
            for direction, allowed_dir in available_path.items():
                if not allowed_dir:
                    dx, dy = DIRECTIONS[direction]
                    neighbor = (x + dx, y + dy)
                    if neighbor in map and neighbor not in visited:
                        visited.add(neighbor)
                        queue.append((neighbor, actual_path + [neighbor]))
        raise MazeError("No path exists between entry and exit")
