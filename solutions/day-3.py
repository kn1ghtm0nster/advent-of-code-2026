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


def count_rotated_squares(grid: List[str]) -> int:
    """Count all rotated squares whose four corners are trees."""
    # start an empty list of tree locations
    trees = []

    # iterate over each row within the grid
    for row_index, row_text in enumerate(grid):
        # iterate over each cell within the row
        for col_index, cell in enumerate(row_text):
            if cell == "#":
                # if the cell contains a tree, record its coordinates
                trees.append((row_index, col_index))

    # convert the list of tree coordinates into a set for faster lookup
    tree_set = set(trees)

    # hold unique squares that will be discovered
    found_squares = set()

    # choose first tree point A
    for i in range(len(trees)):
        # retrieve coordinates from trees list
        a_row, a_col = trees[i]

        # choose second tree point B (only points after A to avoid duplicates)
        for j in range(i + 1, len(trees)):
            b_row, b_col = trees[j]

            # side vector (line) from A to B
            dr = b_row - a_row
            dc = b_col - a_col

            # --- orientation 1 ---
            c = (a_row - dc, a_col + dr)
            d = (b_row - dc, b_col + dr)

            # check if both C and D are trees to form a square
            if c in tree_set and d in tree_set:
                square = tuple(sorted(((a_row, a_col), (b_row, b_col), c, d)))
                found_squares.add(square)

            # --- orientation 2 ---
            c = (a_row + dc, a_col - dr)
            d = (b_row + dc, b_col - dr)

            # check if both C and D are trees to form a square
            if c in tree_set and d in tree_set:
                square = tuple(sorted(((a_row, a_col), (b_row, b_col), c, d)))
                found_squares.add(square)

    return len(found_squares)


def main():
    grid = read_input()
    total = count_squares(grid)
    rotated_total = count_rotated_squares(grid)
    print(f"Total squares: {total}")
    print(f"Total rotated squares: {rotated_total}")


if __name__ == "__main__":
    main()
