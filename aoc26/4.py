from pathlib import Path
from typing import List
from collections import Counter

from utils import read_to_list


def parse_input(path: Path) -> List[str]:
    '''Read the puzzle input and return as a list of lines.'''
    return read_to_list(str(path))

def generate_pattern(length: int) -> List[str]:
    '''Generate a pattern of the given length.'''
    return ["?"] * length

def find_shortest_sequence_length(barcode: str) -> int:
    '''Find the shortest sequence of digits in the barcode.'''
    # If the barcode has one repeated digit, then the shortest sequence is 1
    if len(Counter(barcode)) == 1: return 1

    for length in range(1, len(barcode) + 1):
        pattern = generate_pattern(length)
        valid = True
        for i, c in enumerate(barcode):
            if c == "?": continue

            # Fill the pattern with the current character if it's a wildcard
            if pattern[i % length] == "?":
                pattern[i % length] = c

            # If the pattern already is set on this position
            # and does not match the current character,
            # then the pattern is invalid
            elif pattern[i % length] != c:
                valid = False
                break

        # If the pattern is valid, then it's the shorest possible length
        # (assuming each barcode has at least one valid pattern
        # that is not longer than the barcode itself)
        if valid:
            return length


def part_one(data: List[str]) -> int:
    total = 0
    for barcode in data:
        total += find_shortest_sequence_length(barcode)
        
    return total


def part_two(data: List[str]) -> int:
    giant_barcode = "".join(data)
    shortest_length = find_shortest_sequence_length(giant_barcode)

    return shortest_length
