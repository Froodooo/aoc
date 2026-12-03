from pathlib import Path
from typing import List

from utils import read_to_list


def parse_input(path: Path) -> List[str]:
    '''Read the puzzle input and return as a list of lines.'''
    return [list(line) for line in read_to_list(str(path))]

def extract_trees(data: List[str]) -> List[(int, int)]:
    '''Extract the coordinates of trees from the input data.'''
    trees = []
    for y, row in enumerate(data):
        for x, cell in enumerate(row):
            if cell == '#':
                trees.append((x, y))
    return trees

def count_squares_in_row(trees_in_row: List[(int, int)], trees: List[(int, int)]) -> int:
    '''Count the number of squares in a row formed by the trees.'''
    if len(trees_in_row) < 2:
        return 0

    count = 0
    for (x, y) in trees_in_row:
        for (x2, _) in trees_in_row:
            if x < x2:
                side_length = x2 - x
                if (x, y + side_length) in trees and (x2, y + side_length) in trees:
                    count += 1
                    
    return count

def count_squares(trees: List[(int, int)], nr_of_rows: int) -> int:
    '''Count the number of squares formed by the trees.'''
    count = 0
    for y in range(nr_of_rows):
        trees_in_row = [(x, y) for (x, ty) in trees if y == ty]
        count += count_squares_in_row(trees_in_row, trees)
    return count

def count_rotated_squares_in_row(trees_in_row: List[(int, int)], trees: List[(int, int)]) -> int:
    '''Count the number of squares in a row formed by the trees.'''
    seen = set()
    for (x, y) in trees_in_row:
        for (x2, y2) in trees:
            if x == x2 and y == y2: continue
            if (y2, x) in trees and (y, x2) in trees:
                seen.add(tuple(sorted([(x, y), (x2, y2), (y2, x), (y, x2)])))
                    
    return len(seen)

def count_rotated_squares(trees: List[(int, int)], nr_of_rows: int) -> int:
    '''Count the number of rotated squares formed by the trees.'''
    seen = set()
    for (x, y) in trees:
        for (x2, y2) in trees:
            if (y2, x) in trees and (y, x2) in trees and ((y2, x) not in [(x, y), (x2, y2), (y, x2)] and (y, x2) not in [(x, y), (x2, y2), (y2, x)]):
                seen.add(tuple(sorted([(x, y), (x2, y2), (y2, x), (y, x2)])))
                    
    return len(seen)

def part_one(data: List[str]) -> int:
    '''Solve part one. Replace with puzzle logic.'''
    trees = extract_trees(data)
    count = count_squares(trees, len(data))

    return count


def part_two(data: List[str]) -> int:
    '''Solve part two. Replace with puzzle logic.'''
    trees = extract_trees(data)
    count = count_rotated_squares(trees, len(data))

    return count
