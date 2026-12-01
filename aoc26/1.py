from pathlib import Path
from typing import List

from collections import Counter
from math import prod
from utils import read_to_list


def most_common_ids(ids: List[int], n: int) -> List[int]:
    '''Return the n most common IDs from the list.'''
    ids_counter = Counter(ids)
    return [x[0] for x in ids_counter.most_common(n)]

def least_common_ids(ids: List[int], n: int) -> List[int]:
    '''Return the n least common IDs from the list.'''
    ids_counter = Counter(ids)
    return [x[0] for x in ids_counter.most_common()[:-n-1:-1]]

def parse_input(path: Path) -> List[str]:
    '''Read the puzzle input and return as a list of lines.'''
    return read_to_list(str(path))


def part_one(data: List[str]) -> int:
    ids = [int(x) for x in data]
    three_most_common_ids = most_common_ids(ids, 3)
    common_ids_product = prod(three_most_common_ids)
    return common_ids_product


def part_two(data: List[str]) -> int:
    ids = [int(x) for x in data]
    three_least_common_ids = least_common_ids(ids, 3)
    common_ids_product = prod(three_least_common_ids)
    return common_ids_product
