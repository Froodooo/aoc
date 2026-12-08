from math import isqrt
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

def char_at(seed: str, index: int) -> str:
    '''Return the character at a 0-based index of the extended seed.

    Traces the index back to the original seed without building the
    extended string. Requires a seed of at least 2 characters.
    '''
    seed_length = len(seed)
    while index >= seed_length:
        # Step `s` appends `s` characters, after s(s-1)/2 earlier ones.
        step = (1 + isqrt(1 + 8 * (index - seed_length))) // 2
        offset = index - seed_length - step * (step - 1) // 2
        # The block is reversed, so a higher offset maps to a lower index.
        index = 2 * step - 2 - offset

    return seed[index]

def extract_password_by_index(seed: str, start: int, length: int) -> str:
    first = start - 1
    return ''.join(char_at(seed, i) for i in range(first, first + length))

def part_two(data: List[str]) -> str:
    return extract_password_by_index(data['seed'], data['start'] + 100000000000000, data['length'])
