from pathlib import Path
from typing import List


def read_input():
    """Reads the input from the inputs folder and puzzle-one-input.txt and returns a list of numbers"""
    input_path = Path(__file__).resolve().parent.parent / "inputs" / "puzzle-one-input.txt"
    with input_path.open() as f:
        return [int(line) for line in f.read().splitlines()]


def find_three_most_common(counts: dict[int, int]) -> list[int]:
    """Finds the three most common numbers in the dictionary"""
    return sorted(counts, key=lambda x: counts[x], reverse=True)[:3]


def find_three_least_common(counts: dict[int, int]) -> list[int]:
    """Finds the three least common numbers in the dictionary"""
    return sorted(counts, key=lambda x: counts[x])[:3]


def solve(numbers: List[int]) -> dict[str, int]:
    """Solves first puzzle and returns the result"""

    # read through the numbers list provided

    # for each number in the list count how many times it appears and save that to a dictionary
    counts = {}
    for number in numbers:
        if number in counts:
            counts[number] += 1
        else:
            counts[number] = 1

    # find the three most and least common numbers in the dictionary
    most_common_ints = find_three_most_common(counts)
    least_most_common_ints = find_three_least_common(counts)
    # return the result of multiplying those numbers together in a dict
    return {
        "most_common_ints": most_common_ints[0] * most_common_ints[1] * most_common_ints[2],
        "least_common_ints": least_most_common_ints[0] * least_most_common_ints[1] * least_most_common_ints[2]
    }


def main():
    numbers = read_input()
    result = solve(numbers)
    print("Most common ints:", result["most_common_ints"])
    print("Least common ints:", result["least_common_ints"])


if __name__ == "__main__":
    main()
