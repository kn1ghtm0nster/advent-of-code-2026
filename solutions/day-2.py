from pathlib import Path


def read_input() -> str:
    """Reads input from the inputs folder day-2-input.txt and returns a string"""
    input_path = Path(__file__).resolve().parent.parent / \
        "inputs" / "day-2-input.txt"
    with input_path.open() as f:
        return f.read().strip()


def calculate_waypoint_distance(current: str, destination: str) -> int:
    """Calculates the distance between the current and destination waypoints"""
    matrix = "roygbv"
    curr_idx = matrix.index(current)
    dest_idx = matrix.index(destination)

    return (dest_idx - curr_idx) % len(matrix) or len(matrix)


def calculate_program_distance(program: str) -> int:
    current = "r"
    total_distance = 0

    for destination in program:
        total_distance += calculate_waypoint_distance(current, destination)
        current = destination

    return total_distance


def calculate_rearranged_distance(program: str) -> int:
    remaining = {color: program.count(color) for color in "roygbv"}
    current = "r"
    total_distance = 0

    while any(remaining.values()):
        # find available destination with largest the largest distance
        available_destinations = [color for color,
                                  count in remaining.items() if count > 0]
        destination = max(available_destinations,
                          key=lambda color: calculate_waypoint_distance(current, color))
        total_distance += calculate_waypoint_distance(current, destination)
        current = destination
        remaining[destination] -= 1

    return total_distance


def main():
    program = read_input()

    print(f"Total unordered distance: {calculate_program_distance(program)}")
    print(
        f"Total rearranged distance: {calculate_rearranged_distance(program)}")


if __name__ == "__main__":
    main()
