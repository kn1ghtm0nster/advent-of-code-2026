from pathlib import Path
from typing import List


def read_input() -> List[str]:
    input_file = Path(__file__).resolve().parent.parent / \
        "inputs" / "day-4-input.txt"
    with input_file.open() as f:
        return f.read().splitlines()


def format_input(barcode_lines: List[str]) -> str:
    """Converts a list of barcode lines into a single string."""
    return "".join(barcode_lines)


def pattern_fits(barcode: str, k: int) -> bool:
    """Return whether a repeating pattern of length k can reproduce the barcode."""

    slots = {}
    i = 0

    for i in range(len(barcode)):
        if barcode[i] == "?":
            continue
        slot = i % k
        if slot not in slots:
            slots[slot] = barcode[i]
        elif slots[slot] != barcode[i]:
            return False
    return True


def minimum_instructions(barcode: str) -> int:
    """Return the shortest repeating instruction pattern length for one barcode."""

    for k in range(1, len(barcode) + 1):
        if pattern_fits(barcode, k):
            return k
    return len(barcode)


def main():
    barcode_lines = read_input()
    total = 0
    for barcode in barcode_lines:
        total += minimum_instructions(barcode)
    print(f"Part 1: {total}")

    single_barcode = format_input(barcode_lines)
    print(f"Part 2: {minimum_instructions(single_barcode)}")


if __name__ == "__main__":
    main()
