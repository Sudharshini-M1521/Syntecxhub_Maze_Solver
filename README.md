# Maze Solver using A* Search

A beginner-friendly Python project that finds a shortest route through a
two-dimensional maze using the **A\* (A-star) search algorithm**.

## Features

- Represents a maze as a grid of nodes (cells).
- Supports a start (`S`), goal (`G`), open cells (`.`), and walls (`#`).
- Uses Manhattan distance as the heuristic.
- Moves up, down, left, and right (no diagonal movement).
- Finds a shortest path or reports when the goal is unreachable.
- Prints the solved maze with the route marked as `*`.
- Includes automated unit tests.

## Requirements

- Python 3.8 or newer
- No third-party packages are required.

## Project structure

```text
Syntecxhub_Maze_Solver/
├── main.py
├── sample_maze.txt
├── README.md
├── requirements.txt
├── .gitignore
└── tests/
    └── test_maze_solver.py
```

## Run the project

Open a terminal in this folder and run:

```bash
python main.py
```

To solve a different maze file:

```bash
python main.py --maze sample_maze.txt
```

On some systems, use `python3` instead of `python`.

## Maze format

Create a plain text file where every row has the same number of characters.

| Character | Meaning |
|---|---|
| `S` | Starting cell (exactly one) |
| `G` | Goal cell (exactly one) |
| `.` | Walkable cell |
| `#` | Wall / blocked cell |
| `*` | Part of the displayed solution path |

Example:

```text
#########
#S..#...#
#.#...#.#
#...#..G#
#########
```

The start and goal must not be inside a wall. The maze must be rectangular.

## How A* works

A* chooses which node to explore using:

**f(n) = g(n) + h(n)**

- `g(n)` is the cost from the start to the current cell.
- `h(n)` is the estimated cost from the current cell to the goal.
- `f(n)` is the estimated total route cost through that cell.

This project uses **Manhattan distance**:

**h(n) = |rowₙ - row_goal| + |columnₙ - column_goal|**

Each move costs 1. Since movement is only up, down, left, or right,
Manhattan distance is an appropriate heuristic. With this heuristic,
A* finds a shortest path when one exists.

## Run the tests

From the project folder:

```bash
python -m unittest discover -s tests -v
```

The tests cover maze parsing, shortest-path finding, unreachable goals,
the start-equals-goal case, the heuristic, and invalid maze input.

## Understanding the code

1. `parse_maze()` reads the grid and finds `S` and `G`.
2. `get_neighbors()` returns the walkable cells next to a cell.
3. `heuristic()` estimates the remaining distance to the goal.
4. `a_star()` explores the most promising cells using a priority queue.
5. `reconstruct_path()` follows parent links to build the final route.
6. `display_maze()` prints the route on the grid.

## GitHub submission

Create a **public** GitHub repository named:

`Syntecxhub_Maze_Solver`

Then upload the contents of this project folder (not the ZIP file alone).
For command-line Git:

```bash
git init
git add .
git commit -m "Add A* maze solver project"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/Syntecxhub_Maze_Solver.git
git push -u origin main
```

Replace `YOUR-USERNAME` with your GitHub username. If Git says the remote
already exists, check it with `git remote -v` rather than adding it again.

After pushing, open the repository on GitHub and confirm that `main.py`,
`README.md`, `sample_maze.txt`, and `tests/` are visible. Submit that
repository URL through the official internship submission form.
