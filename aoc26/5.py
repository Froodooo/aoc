from collections import deque
from pathlib import Path
from typing import List
from itertools import product

from utils import read_to_string


OCT = "oct"
BKSP = "bksp"
REP = "replace"
DIV = "divide"
MUL = "multiply"
NUM = "number"


def parse_input(path: Path) -> List[str]:
    '''Read the puzzle input and return as a list of lines.'''
    buttons = read_to_string(str(path)).replace('[', '').replace(']', '').split()
    parsed_buttons = []
    for button in buttons:
        if button == "oct":
            parsed_buttons.append((OCT, ))
        elif button == "bksp":
            parsed_buttons.append((BKSP, ))
        elif "->" in button:
            parsed_buttons.append((REP, [int(x) for x in button.split("->")]))
        elif "/" in button:
            parsed_buttons.append((DIV, int(button[1:])))
        elif "*" in button:
            parsed_buttons.append((MUL, int(button[1:])))
        else:
            parsed_buttons.append((NUM, int(button)))
        
    return parsed_buttons

def press_button(button: tuple, current_value: int) -> int:
    '''Simulate pressing a button and return the new value.'''
    new_value = None

    if button[0] == OCT:
        new_value = int(f"{current_value:o}")
    elif button[0] == BKSP:
        new_value =  current_value // 10
    elif button[0] == REP:
        new_value =  int(str(current_value).replace(str(button[1][0]), str(button[1][1])))
    elif button[0] == DIV:
        new_value =  current_value // button[1]
    elif button[0] == MUL:
        new_value =  current_value * button[1]
    elif button[0] == NUM:
        new_value =  int(str(current_value) + str(button[1]))

    return new_value if len(str(new_value)) <= 4 else current_value

def push_x_buttons(buttons: List[tuple], x: int) -> int:
    '''Simulate pressing a sequence of buttons and return the final value.'''
    possible_values = set()
    button_combinations = list(product(buttons, repeat=x))
    for button_combo in button_combinations:
        value = 0
        for button in button_combo:
            value = press_button(button, value)
        possible_values.add(value)

    return possible_values

def part_one(buttons: List[tuple]) -> int:
    button_values = push_x_buttons(buttons, 3)

    return sum(button_values)


def part_two(buttons: List[str]) -> int:
    button_values = set()
    queue = deque([0])

    while queue:
        current_value = queue.popleft()
        if current_value in button_values: continue
        button_values.add(current_value)

        # Continue to press buttons until we reach a value with more than 4 digits.
        # This limit prevents infinite loops.
        for button in buttons:
            new_value = press_button(button, current_value)
            if len(str(new_value)) <= 4:
                queue.append(new_value)

    return sum(button_values)
