from pathlib import Path
from typing import List

from utils import read_to_list

NORTH = (-1, 0)
SOUTH = (1, 0) 
EAST = (0, 1)
WEST = (0, -1)

def print_board(board: List[str]) -> None:
    '''Print the board to the console.'''
    for row in board:
        print(''.join(row))

def parse_input(path: Path) -> List[str]:
    '''Read the puzzle input and return as a list of lines.'''
    return [list(x) for x in read_to_list(str(path))]
        
def is_trace(board: List[str], row: int, col: int, trace: List[str]) -> bool:
    '''Return True if the given cell is a specific trace.'''
    if row < 0 or row >= len(board) or col < 0 or col >= len(board[row]):
        return False
    
    return board[row][col] in trace

def is_blocked(board: List[str], row: int, col: int, direction: tuple) -> bool:
    '''Return True if the given cell is blocked by a wall in the specified direction.'''
    new_row = row + direction[0]
    new_col = col + direction[1]
    if new_row < 0 or new_row >= len(board) or new_col < 0 or new_col >= len(board[row]):
        return True
    
    if board[new_row][new_col] == '#':
        return True
    
    if direction == NORTH and board[new_row][new_col] in ['#', 'L', 'J', '-']:
        return True
    if direction == SOUTH and board[new_row][new_col] in ['#', 'F', '7', '-']:
        return True
    if direction == EAST and board[new_row][new_col] in ['#', 'F', 'L', '|']:
        return True
    if direction == WEST and board[new_row][new_col] in ['#', '7', 'J', '|']:
        return True

    return False

def repair_trace(board: List[str], row: int, col: int) -> str:
    '''Return a list of open sides for the given cell.'''
    if board[row][col] != '.':
        return None
    
    open_sides = []
    for direction in [NORTH, SOUTH, EAST, WEST]:
        if is_blocked(board, row, col, direction):
            continue
        else:
            open_sides.append(direction)
    
    if EAST in open_sides and SOUTH in open_sides and len(open_sides) == 2 or (is_trace(board, row, col + 1, ['-', '7', 'J']) and is_trace(board, row + 1, col, ['|', 'L', 'J'])):
        return 'F'
    elif SOUTH in open_sides and WEST in open_sides and len(open_sides) == 2 or (is_trace(board, row + 1, col, ['|', 'L', 'J']) and is_trace(board, row, col - 1, ['-', 'F', 'L'])):
        return '7'
    elif WEST in open_sides and NORTH in open_sides and len(open_sides) == 2 or (is_trace(board, row, col - 1, ['-', 'F', 'L']) and is_trace(board, row - 1, col, ['|', 'F', '7'])):
        return 'J'
    elif NORTH in open_sides and EAST in open_sides and len(open_sides) == 2 or (is_trace(board, row - 1, col, ['|', 'F', '7']) and is_trace(board, row, col + 1, ['-', '7', 'J'])):
        return 'L'
    elif NORTH in open_sides and SOUTH in open_sides and len(open_sides) == 2 or (is_trace(board, row - 1, col, ['|', 'F', '7']) and is_trace(board, row + 1, col, ['|', 'L', 'J'])):
        return '|'
    elif EAST in open_sides and WEST in open_sides and len(open_sides) == 2 or (is_trace(board, row, col - 1, ['-', 'F', 'L']) and is_trace(board, row, col + 1, ['-', '7', 'J'])):
        return '-'
    else:
        return None

def repair_board(board: List[str]) -> List[str]:
    '''Repair the board based on the puzzle input.'''
    is_repaired = False
    while not is_repaired:
        is_repaired = True
        for row in range(len(board)):
            for col in range(len(board[row])):
                repaired_trace = repair_trace(board, row, col)
                if repaired_trace:
                    board[row][col] = repaired_trace
                    is_repaired = False
    
    return board

def calculate_execution_time(board: List[str]) -> int:
    '''Calculate the execution time based on the repaired board.'''
    total_time = 0
    for row in range(len(board)):
        for col in range(len(board[row])):
            trace_time = 0
            if board[row][col] == '|':
                trace_time = 2
            elif board[row][col] == '-':
                trace_time = 3
            elif board[row][col] == 'F':
                trace_time = 5
            elif board[row][col] == '7':
                trace_time = 7
            elif board[row][col] == 'L':
                trace_time = 11
            elif board[row][col] == 'J':
                trace_time = 13
            trace_time *= 1 + row + (col * 1000)
            total_time += trace_time

    return total_time

def part_one(data: List[str]) -> int:
    board = repair_board(data)
    execution_time = calculate_execution_time(board)
    return execution_time

def part_two(data: List[str]) -> int:
    '''Solve part two. Replace with puzzle logic.'''
    # TODO: implement
    return 0
