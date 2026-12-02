from pathlib import Path
from typing import List
from collections import Counter
from functools import lru_cache

from utils import read_to_line


PATTERN = {
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5
}

def parse_input(path: Path) -> List[str]:
    '''Read the puzzle input and return as a list of lines.'''
    return list(read_to_line(str(path)))

@lru_cache()
def calculate_next_distance(current_position: int, next_position: int) -> int:
    return next_position - current_position if next_position > current_position else next_position - current_position + 6

def calculate_total_distance(waypoints: List[str]) -> int:
    position = 0
    total_distance = 0

    for waypoint in waypoints:
            next_position = PATTERN[waypoint]
            total_distance += calculate_next_distance(position, next_position)
            position = next_position

    return total_distance

def rearrange_waypoints(data: List[str]) -> List[str]:
    counted_waypoints = Counter(data)
    order = ["r", "v", "b", "g", "y", "o"]
    rearranged = []

    for waypoint in order:
        if waypoint in counted_waypoints:
            rearranged.extend([waypoint] * counted_waypoints[waypoint])

    return rearranged

def part_one(data: List[str]) -> int:
    total_distance = calculate_total_distance(data)

    return total_distance


def part_two(data: List[str]) -> int:
    reaarranged_waypoints = rearrange_waypoints(data)
    total_distance = calculate_total_distance(reaarranged_waypoints)

    return total_distance
