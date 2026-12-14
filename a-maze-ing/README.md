*This project has been created as part of the 42 curriculum by gfranca, guicarva.*

# A-Maze-ing

## Description

A-Maze-ing is a Python maze generator with a graphical MiniLibX display. It reads
maze dimensions and options from a configuration file, generates a maze, finds a
shortest route from its entry to its exit, and writes the result in the hexadecimal
format required by the project subject.

The generator supports two modes:

- `PERFECT=True` generates a perfect maze, with a unique route between
  reachable corridor cells (apart from the isolated 42 pattern).
- `PERFECT=False` opens additional passages to create loops and reduce dead-ends,
  for a Pac-Man-like board.

When the maze is large enough, the generator reserves fully closed cells to draw
the 42 pattern. The graphical view marks the entry, exit, walls, and solution.

## Features

- Random maze generation with an optional seed for reproducible results.
- Perfect and non-perfect generation modes.
- Shortest-path calculation using breadth-first search (BFS).
- Hexadecimal maze export to the configured output file.
- MiniLibX visualization and interactive controls:
  - `SPACE`: generate another maze.
  - `R`: show or hide the shortest path.
  - `C`: change the wall colour.
  - `F`: change the 42 pattern colour.
  - `ESC`: close the window.

## Requirements

- Python 3.10 or newer.
- Ubuntu/Linux with a graphical display available to MiniLibX.
- The MiniLibX Python wheel bundled in `mlx-2.2.tgz`.

## Instructions

Create the virtual environment and install the bundled MiniLibX wheel and
development tools:

```bash
make install
```

Run the program with the default configuration:

```bash
make run
```

To use another configuration file, pass it through `CONFIG`. The default is
[`config.txt`](./config.txt):

```bash
make run CONFIG=my_config.txt
```

The output is written to the path specified by `OUTPUT_FILE`.

To check an exported maze with the included analyzer:

```bash
python3 maze_analyzer.py maze.txt
```

To build the reusable generator wheel from the repository root:

```bash
make package
```

This creates `mazegen-1.0.0-py3-none-any.whl` in the repository root. Another
project can install it with:

```bash
python3 -m pip install ./mazegen-1.0.0-py3-none-any.whl
```

The `Makefile` also provides `run`, `debug`, `package`, `clean`, and
lint targets. `make package` builds the reusable wheel in the repository root.

### Test the packaged generator with the application

The following reproduces the reusable-module evaluation: build the wheel in
the project virtual environment, install it in a separate virtual environment,
then run the application from a temporary copy that does not contain
`maze_gen.py`. This verifies that the application uses the installed package.
Run these commands from the repository root on a machine with a graphical
display:

```bash
set -e
PROJECT="$PWD"

# Build the wheel in the project virtual environment.
make venv
make package

# Create a separate environment and install the newly built wheel.
CHECK_DIR="$(mktemp -d)"
python3 -m venv "$CHECK_DIR/venv"
"$CHECK_DIR/venv/bin/python" -m pip install --no-deps \
  "$PROJECT/mazegen-1.0.0-py3-none-any.whl"

# Install the bundled MiniLibX wheel, preserving its valid wheel filename.
tar -xOf "$PROJECT/mlx-2.2.tgz" \
  ubuntu/mlx-2.2-py3-none-any.whl \
  > "$CHECK_DIR/mlx-2.2-py3-none-any.whl"
"$CHECK_DIR/venv/bin/python" -m pip install \
  "$CHECK_DIR/mlx-2.2-py3-none-any.whl"

# Copy the app and its assets, but not maze_gen.py.
mkdir "$CHECK_DIR/app"
cp "$PROJECT/a_maze_ing.py" \
   "$PROJECT/maze_visu.py" \
   "$PROJECT/parse_config.py" \
   "$PROJECT/config.txt" \
   "$CHECK_DIR/app/"
cp -R "$PROJECT/assets" "$CHECK_DIR/app/"

# Run the app using the installed mazegen package.
cd "$CHECK_DIR/app"
"$CHECK_DIR/venv/bin/python" a_maze_ing.py config.txt
```

The maze should appear in the MiniLibX window. Close it with `ESC`. Keep the
terminal open while testing because `CHECK_DIR` identifies the temporary
environment and app copy.

## Configuration file

The file contains one `KEY=VALUE` pair per line. Lines starting with `#` and
empty lines are ignored.

| Key | Required | Description | Example |
| --- | --- | --- | --- |
| `WIDTH` | Yes | Maze width in cells. | `WIDTH=16` |
| `HEIGHT` | Yes | Maze height in cells. | `HEIGHT=16` |
| `ENTRY` | Yes | Entry coordinates as `x,y`. | `ENTRY=0,0` |
| `EXIT` | Yes | Exit coordinates as `x,y`. | `EXIT=0,6` |
| `OUTPUT_FILE` | Yes | File to which the generated maze is written. | `OUTPUT_FILE=maze.txt` |
| `PERFECT` | Yes | `True` for a perfect maze; `False` for the non-perfect mode. | `PERFECT=False` |
| `SEED` | No | Integer seed for repeatable generation. If omitted, no fixed seed is used. | `SEED=42` |

For example:

```ini
WIDTH=16
HEIGHT=16
ENTRY=0,0
EXIT=0,6
OUTPUT_FILE=maze.txt
PERFECT=False
# SEED=42
```

## Output format

The output contains one hexadecimal digit per cell, with one row per line.
Each digit encodes closed walls: bit 0 is North, bit 1 East, bit 2 South, and bit
3 West. After the grid and a blank line, the file contains the entry coordinates,
the exit coordinates, and the shortest path as `N`, `E`, `S`, and `W` characters,
each on its own line.

## Algorithm and technical choices

`MazeGen` uses an iterative depth-first search (DFS), also known as the
recursive-backtracker approach. It was chosen because it is straightforward to
implement with a stack, produces connected corridors, and naturally creates a
perfect maze before extra passages are opened. A seeded `random.Random`
instance makes generation repeatable when a seed is provided.

In non-perfect mode, the generator opens additional walls around dead-end cells
to add alternate routes. The solution is calculated separately with BFS, which
visits cells in increasing distance from the entry and therefore finds a
shortest path.

## Reusable generator

The generator logic is in [`maze_gen.py`](./maze_gen.py), separate from the
visualization. `MazeGen` accepts the maze width, height, and an optional seed.
`generate()` returns the cell structure, and `resolution()` returns a shortest
path as a list of `(x, y)` coordinates.

Basic example:

```python
from maze_gen import MazeGen

entry = (0, 0)
exit_cell = (0, 6)

generator = MazeGen(width=16, height=16, seed=42)
cells = generator.generate(
    perfect=False,
    entry=entry,
    exit_cell=exit_cell,
)
solution = generator.resolution(entry, exit_cell)

print(cells[(0, 0)])  # Wall states for the cell at (0, 0)
print(solution)       # Shortest route as a list of coordinates
```

Each cell is keyed by its `(x, y)` coordinate and stores booleans for `N`, `E`,
`S`, and `W`; `True` means that wall is closed. The `pyproject.toml` configures
`maze_gen.py` as the `mazegen` package module. The generator uses only the
Python standard library; MiniLibX is needed by the graphical application, not
by the reusable package.

## Team and project management

The work was developed collaboratively without a strict division of tasks.
`guicarva` handled much of the maze-generation logic and early research, while
`gfranca` spent somewhat more time refining the visual presentation. Both
members worked together to investigate and implement solutions.

We consider collaboration a strength. In retrospect, starting with a
simpler architecture might have made the early implementation easier; no other
specific process issue was identified.

## Resources

- [Python documentation](https://docs.python.org/3/)
- [Maze generation algorithms](https://en.wikipedia.org/wiki/Maze_generation_algorithm)
- [Breadth-first search](https://en.wikipedia.org/wiki/Breadth-first_search)
- [MiniLibX documentation](https://harm-smits.github.io/42docs/libs/minilibx)
- The `maze_analyzer.py` script in this repository, used to validate generated
  maze files.

AI tools were used as a reference and to clarify complex concepts. They helped
with explanations and research; the team reviewed and integrated the resulting
ideas into the project.
