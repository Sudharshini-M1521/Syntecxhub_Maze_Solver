"""Maze Solver using A* Search.

Run:
    python main.py
    python main.py --maze sample_maze.txt
    python main.py --help
"""

import argparse
import heapq
from itertools import count
from pathlib import Path
from typing import Dict, List, Optional, Tuple

Position = Tuple[int, int]
Grid = List[List[str]]

WALL = "#"
OPEN = "."
START = "S"
GOAL = "G"
PATH = "*"


def parse_maze(lines: List[str]) -> Tuple[Grid, Position, Position]:
    """Convert text rows into a grid and locate exactly one S and one G."""
    cleaned = [line.rstrip("\n\r") for line in lines if line.strip()]
    if not cleaned:
        raise ValueError("The maze is empty.")

    width = len(cleaned[0])
    if any(len(row) != width for row in cleaned):
        raise ValueError("All maze rows must have the same width.")

    grid = [list(row) for row in cleaned]
    starts = []
    goals = []

    for r, row in enumerate(grid):
        for c, cell in enumerate(row):
            if cell not in (WALL, OPEN, START, GOAL):
                raise ValueError(
                    f"Invalid character {cell!r} at row {r + 1}, column {c + 1}. "
                    "Use '#', '.', 'S', or 'G'."
                )
            if cell == START:
                starts.append((r, c))
            elif cell == GOAL:
                goals.append((r, c))

    if len(starts) != 1:
        raise ValueError("The maze must contain exactly one start point 'S'.")
    if len(goals) != 1:
        raise ValueError("The maze must contain exactly one goal point 'G'.")

    return grid, starts[0], goals[0]


def heuristic(a: Position, b: Position) -> int:
    """Manhattan distance: suitable for four-direction movement."""
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def get_neighbors(position: Position, grid: Grid) -> List[Position]:
    """Return walkable neighbors (up, down, left, right)."""
    row, col = position
    candidates = [
        (row - 1, col),
        (row + 1, col),
        (row, col - 1),
        (row, col + 1),
    ]
    neighbors = []
    for r, c in candidates:
        if 0 <= r < len(grid) and 0 <= c < len(grid[0]):
            if grid[r][c] != WALL:
                neighbors.append((r, c))
    return neighbors


def reconstruct_path(
    came_from: Dict[Position, Position], current: Position
) -> List[Position]:
    """Follow parent pointers backward, then reverse the result."""
    path = [current]
    while current in came_from:
        current = came_from[current]
        path.append(current)
    path.reverse()
    return path


def a_star(
    grid: Grid, start: Position, goal: Position
) -> Tuple[Optional[List[Position]], int]:
    """Find a shortest path with A*.

    Returns (path, visited_count). The path includes start and goal.
    If no route exists, path is None.
    """
    if not grid or not grid[0]:
        raise ValueError("The grid must not be empty.")

    rows, cols = len(grid), len(grid[0])
    for name, (r, c) in (("start", start), ("goal", goal)):
        if not (0 <= r < rows and 0 <= c < cols):
            raise ValueError(f"The {name} position is outside the grid.")
        if grid[r][c] == WALL:
            raise ValueError(f"The {name} position cannot be a wall.")

    tie_breaker = count()
    open_heap = [(heuristic(start, goal), 0, next(tie_breaker), start)]
    came_from: Dict[Position, Position] = {}
    g_score = {start: 0}
    closed = set()
    visited_count = 0

    while open_heap:
        _, current_cost, _, current = heapq.heappop(open_heap)

        # Ignore outdated heap entries.
        if current_cost != g_score.get(current):
            continue
        if current in closed:
            continue

        closed.add(current)
        visited_count += 1

        if current == goal:
            return reconstruct_path(came_from, current), visited_count

        for neighbor in get_neighbors(current, grid):
            tentative_g = current_cost + 1
            if tentative_g < g_score.get(neighbor, float("inf")):
                came_from[neighbor] = current
                g_score[neighbor] = tentative_g
                f_score = tentative_g + heuristic(neighbor, goal)
                heapq.heappush(
                    open_heap,
                    (f_score, tentative_g, next(tie_breaker), neighbor),
                )

    return None, visited_count


def display_maze(
    grid: Grid, path: Optional[List[Position]] = None
) -> None:
    """Print the maze, marking the discovered route with '*'. """
    display = [row[:] for row in grid]
    if path:
        for r, c in path:
            if display[r][c] not in (START, GOAL):
                display[r][c] = PATH

    print("\n".join("".join(row) for row in display))


def load_maze(file_path: Path) -> Tuple[Grid, Position, Position]:
    """Read a maze text file."""
    try:
        lines = file_path.read_text(encoding="utf-8").splitlines()
    except OSError as exc:
        raise ValueError(f"Could not read maze file: {exc}") from exc
    return parse_maze(lines)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Find the shortest route through a maze using A* Search."
    )
    parser.add_argument(
        "--maze",
        type=Path,
        default=Path(__file__).with_name("sample_maze.txt"),
        help="Path to a text file containing the maze (default: sample_maze.txt).",
    )
    args = parser.parse_args()

    try:
        grid, start, goal = load_maze(args.maze)
        path, visited = a_star(grid, start, goal)
    except ValueError as error:
        parser.error(str(error))

    print("MAZE SOLVER - A* SEARCH")
    print("Legend: # = wall, . = open, S = start, G = goal, * = path")
    print("\nOriginal maze:")
    display_maze(grid)

    print("\nSolved maze:")
    display_maze(grid, path)

    if path is None:
        print("\nNo path exists. The goal is unreachable.")
    else:
        print(f"\nShortest path length: {len(path) - 1} steps")
        print(f"Path coordinates (row, column): {path}")
    print(f"Visited nodes: {visited}")


if __name__ == "__main__":
    main()
