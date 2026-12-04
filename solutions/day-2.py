from pathlib import Path


def read_input() -> str:
    """Reads input from the inputs folder day-2-input.txt and returns a string"""
    input_path = Path(__file__).resolve().parent.parent / \
        "inputs" / "day-2-input.txt"
    with input_path.open() as f:
        return f.read().strip()


def calculate_distance(current: str, destination: str) -> int:
    """Calculates the distance between the current and destination waypoints"""
    matrix = "roygbv"
    curr_idx = matrix.index(current)
    dest_idx = matrix.index(destination)

    return (dest_idx - curr_idx) % len(matrix) or len(matrix)


def main():
    unordered_program = read_input()
    current = "r"
    total_distance = 0

    for destination in unordered_program:
        total_distance += calculate_distance(current, destination)
        current = destination

    print(f"Total distance: {total_distance}")


if __name__ == "__main__":
    main()
