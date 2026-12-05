from pathlib import Path
from typing import List


def read_input() -> List[str]:
    input_file = Path(__file__).resolve().parent.parent / \
        "inputs" / "day-4-input.txt"
    with input_file.open() as f:
        return f.read().splitlines()


def pattern_fits(barcode: str, k: int) -> bool:
    """Return whether a repeating pattern of length k can reproduce the barcode."""
    # TODO: Check the barcode one position at a time.
    # i = current character position
    # i % k = which slot in the k-character pattern is used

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
    # TODO: Try k = 1, then 2, then 3, ... until pattern_fits is True.
    for k in range(1, len(barcode) + 1):
        if pattern_fits(barcode, k):
            return k


def main():
    barcode_lines = read_input()
    total = 0
    for barcode in barcode_lines:
        total += minimum_instructions(barcode)
    print(total)


if __name__ == "__main__":
    main()
