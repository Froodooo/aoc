from pathlib import Path
from typing import List, Dict, Tuple
from z3 import *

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
    instructions = parse_instructions(data)
    shovel = next((loc, instr_type, coordinates) for loc, instr_type, coordinates in instructions if loc == "SHOVEL")
    x, y = find_location(shovel, instructions)

    # Replace the shovel's location in the instructions
    updated_instructions = [(loc, instr_type, coordinates) if loc != "SHOVEL" else ("SHOVEL", LOCATION, (x, y)) for loc, instr_type, coordinates in instructions]

    # Create a Z3 solver
    solver = Solver()

    # Create Z3 variables for the shovel's location
    for instruction in updated_instructions:
        loc, instr_type, coordinates = instruction
        if instr_type == LOCATION:
            x_var = Int(f"{loc}_x")
            y_var = Int(f"{loc}_y")
            solver.add(x_var == coordinates[0])
            solver.add(y_var == coordinates[1])
        elif instr_type == RELATIVE:
            (x_offset, y_offset), relative_location = coordinates
            x_var = Int(f"{loc}_x")
            y_var = Int(f"{loc}_y")
            x_rel_var = Int(f"{relative_location}_x")
            y_rel_var = Int(f"{relative_location}_y")
            solver.add(x_var == x_rel_var + x_offset)
            solver.add(y_var == y_rel_var + y_offset)
        elif instr_type == BETWEEN:
            left, right = coordinates
            x_left_var = Int(f"{left}_x")
            y_left_var = Int(f"{left}_y")
            x_right_var = Int(f"{right}_x")
            y_right_var = Int(f"{right}_y")
            x_var = Int(f"{loc}_x")
            y_var = Int(f"{loc}_y")
            solver.add(x_var * 2 == x_left_var + x_right_var)
            solver.add(y_var * 2 == y_left_var + y_right_var)

    # Check if the constraints are satisfiable
    if solver.check() == sat:
        model = solver.model()
        x = model[Int("X_x")].as_long()
        y = model[Int("X_y")].as_long()
        return x, y
    else:
        raise ValueError("No solution found for the shovel's location.")
