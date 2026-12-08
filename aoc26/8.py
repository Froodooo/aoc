from pathlib import Path
from typing import List

from utils import read_to_list


def parse_input(path: Path) -> List[str]:
    '''Read the puzzle input and return as a list of lines.'''
    lines = read_to_list(str(path))
    seed = lines[0].replace('Seed: ', '')
    start = int(lines[1].replace('Password start: ', ''))
    length = int(lines[2].replace('Password length: ', ''))
    return {'seed': seed, 'start': start, 'length': length}

def extend_seed(seed: str, start: int, length: int) -> str:
    step = 1
    while len(seed) < start + length:
        start_index = step - 1
        end_index = (step - 1) + step
        subseed = seed[start_index:end_index]
        seed += subseed[::-1]
        step += 1

    return seed

def extract_password(seed: str, start: int, length: int) -> str:
    return seed[start-1:start + length - 1]

def part_one(data: List[str]) -> int:
    seed = data['seed']
    extended_seed = extend_seed(seed, data['start'], data['length'])

    return extract_password(extended_seed, data['start'], data['length'])

def part_two(data: List[str]) -> int:
    '''Solve part two. Replace with puzzle logic.'''
    # TODO: implement
    return 0
