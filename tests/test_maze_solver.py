import unittest

from main import a_star, parse_maze, heuristic


class TestMazeSolver(unittest.TestCase):
    def test_parse_maze_finds_start_and_goal(self):
        grid, start, goal = parse_maze(["S..", ".#G"])
        self.assertEqual(start, (0, 0))
        self.assertEqual(goal, (1, 2))
        self.assertEqual(grid[1][1], "#")

    def test_finds_shortest_path(self):
        grid, start, goal = parse_maze([
            "S..",
            ".#.",
            "..G",
        ])
        path, _ = a_star(grid, start, goal)
        self.assertIsNotNone(path)
        self.assertEqual(path[0], start)
        self.assertEqual(path[-1], goal)
        self.assertEqual(len(path) - 1, 4)

    def test_unreachable_goal(self):
        grid, start, goal = parse_maze([
            "S#G",
            "###",
            "...",
        ])
        path, _ = a_star(grid, start, goal)
        self.assertIsNone(path)

    def test_start_equals_goal(self):
        grid = [["S"]]
        path, visited = a_star(grid, (0, 0), (0, 0))
        self.assertEqual(path, [(0, 0)])
        self.assertEqual(visited, 1)

    def test_manhattan_heuristic(self):
        self.assertEqual(heuristic((1, 2), (4, 6)), 7)

    def test_invalid_maze_missing_goal(self):
        with self.assertRaises(ValueError):
            parse_maze(["S..", "..."])

    def test_invalid_maze_non_rectangular(self):
        with self.assertRaises(ValueError):
            parse_maze(["S..", ".G"])


if __name__ == "__main__":
    unittest.main()
