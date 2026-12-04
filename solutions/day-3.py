from pathlib import Path
from typing import List


def read_input() -> List[str]:
    """Read the day 3 map into a list of grid rows."""
    input_file = Path(__file__).resolve().parent.parent / \
        "inputs" / "day-3-input.txt"
    with input_file.open() as f:
        return [line.strip() for line in f]


def is_square_top_left(grid: List[str], row: int, col: int, size: int) -> bool:
    """Return True when the 4 corners of a square are all trees."""

    top_left = grid[row][col]
    top_right = grid[row][col + size]
    bottom_left = grid[row + size][col]
    bottom_right = grid[row + size][col + size]

    # if all four corners are trees, return True (we found a square)
    return top_left == "#" and top_right == "#" and bottom_left == "#" and bottom_right == "#"


def count_squares(grid: List[str]) -> int:
    """Count all grid-aligned squares whose four corners are trees."""
    rows = len(grid)
    cols = len(grid[0]) if rows else 0
    total = 0

    for row in range(rows):
        for col in range(cols):
            if grid[row][col] != "#":
                continue

            max_size = min(rows - 1 - row, cols - 1 - col)
            for size in range(1, max_size + 1):
                if is_square_top_left(grid, row, col, size):
                    total += 1

    return total


def main():
    grid = read_input()
    total = count_squares(grid)
    print(f"Total squares: {total}")


if __name__ == "__main__":
    main()
