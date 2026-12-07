from pathlib import Path
from typing import List, Dict, Tuple
import z3

from utils import read_to_list


LOCATION = "location"
RELATIVE = "relative"
BETWEEN = "between"


def parse_input(path: Path) -> List[str]:
    '''Read the puzzle input and return as a list of lines.'''
    return read_to_list(str(path))

def parse_instructions(data: List[str]) -> List[tuple]:
    '''Parse the instructions from the input data.'''
    instructions = []
    for line in data:
        if "is at" in line:
            parts = line.split(" is at ")
            location = parts[0]
            x, y = map(int, parts[1].split(","))
            instructions.append((location, LOCATION, (x, y)))
        elif "from" in line:
            parts = line.split(" ")
            location = parts[0]
            x, y = map(int, parts[2].split(","))
            relative_location = parts[4]
            instructions.append((location, RELATIVE, ((x, y), relative_location)))
        elif "between" in line:
            parts = line.split(" ")
            location = parts[0]
            left = parts[3]
            right = parts[5]
            instructions.append((location, BETWEEN, (left, right)))

    return instructions

def find_location(current: tuple, instructions: List[tuple]) -> tuple:
    '''Find the location of the shovel based on the instructions.'''
    loc, instr_type, coordinates = current
    if instr_type == LOCATION:
        return coordinates
    elif instr_type == RELATIVE:
        (x, y), relative_location = coordinates
        x_rel, y_rel = find_location(next((loc, instr_type, coordinates) for loc, instr_type, coordinates in instructions if loc == relative_location), instructions)
        return (x + x_rel, y + y_rel)
    elif instr_type == BETWEEN:
        left, right = coordinates
        x_left, y_left = find_location(next((loc, instr_type, coordinates) for loc, instr_type, coordinates in instructions if loc == left), instructions)
        x_right, y_right = find_location(next((loc, instr_type, coordinates) for loc, instr_type, coordinates in instructions if loc == right), instructions)
        return ((x_left + x_right) // 2, (y_left + y_right) // 2)

def part_one(data: List[str]) -> Tuple[int, int]:
    instructions = parse_instructions(data)
    shovel = next((loc, instr_type, coordinates) for loc, instr_type, coordinates in instructions if loc == "SHOVEL")
    x, y = find_location(shovel, instructions)
    return x, y

def part_two(data: List[str]) -> Tuple[int, int]:
    return 0,0