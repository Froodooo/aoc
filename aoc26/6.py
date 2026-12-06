from pathlib import Path
from typing import List

from utils import read_to_list


def parse_input(path: Path) -> List[str]:
    '''Read the puzzle input and return as a list of lines.'''
    return read_to_list(str(path))

def build_graph(data: List[str]) -> dict:
    '''Build a graph representation of the input data.'''
    graph = {}
    for line in data:
        node, edges = line.split("-")
        node = int(node)
        edge_list = [int(x) for x in edges.split(",")]

        # Add the node and its edges to the graph
        if node not in graph:
            graph[node] = set(edge_list)
        else:
            graph[node].update(edge_list)

        # Add the edges to the graph, ensuring they point back to the node
        for edge in edge_list:
            if edge not in graph:
                graph[edge] = set([node])
            else:
                graph[edge].add(node)

    return graph

def find_center(graph: dict) -> int:
    '''Find the center of the graph.'''
    while len(graph) > 1:
        # Find the edge nodes (nodes with two connections)
        edge_nodes = [node for node, edges in graph.items() if len(edges) in [2, 3]]

        # Remove the edge nodes from the graph
        for node in edge_nodes:
            neighbors = list(graph[node])
            for neighbor in neighbors:
                graph[neighbor].remove(node)
            del graph[node]

    return next(iter(graph)) if graph else 0

def part_one(data: List[str]) -> int:
    graph = build_graph(data)
    center = find_center(graph)
    return center


def part_two(data: List[str]) -> int:
    graph = build_graph(data)

    seen = set()
    coordinates_map = {}
    row_counter = 0
    column_counter = 0

    # Map a first row
    # Find a corner node (a node with two edges)
    corner = [node for node, edges in graph.items() if len(edges) == 2][0]
    seen.add(corner)
    coordinates_map[corner] = (row_counter, column_counter)
    column_counter += 1

    # Map the rest of the nodes in the first row
    next_node = [node for node in graph[corner] if node not in seen and len(graph[node]) == 3][0]
    seen.add(next_node)
    coordinates_map[next_node] = (row_counter, column_counter)
    column_counter += 1

    print(coordinates_map)
    print(graph[965])
    print(graph[680])
    print(graph[1603])
    print(graph[597])

    found_edge = False
    while not found_edge:
        new_node = [node for node in graph[next_node] if node not in seen][0]
        seen.add(new_node)
        coordinates_map[new_node] = (row_counter, column_counter)
        column_counter += 1
        if len(graph[new_node]) == 2:
            found_edge = True

    row_counter += 1

    found_all = False
    while not found_all:
        # Find the next row
        next_row = [node for node in graph if node not in seen and any(neighbor in seen for neighbor in graph[node])]
        column_counter = 0

        # The next node is the leftmost node in the next row,
        # below the last corner node found in the previous row
        next_node = [node for node in next_row if corner in graph[node]][0]
        corner = next_node
        seen.add(corner)
        coordinates_map[corner] = (row_counter, column_counter)
        column_counter += 1

        # Find the rest of the row
        found_edge = False
        while not found_edge:
            # new node is the intersection of the next row and the neighbors of the last node found
            new_node = [node for node in graph[next_node] if node in next_row and node not in seen][0]
            seen.add(new_node)
            next_node = new_node
            coordinates_map[new_node] = (row_counter, column_counter)
            column_counter += 1
            # Stop if all nodes in next_row have been found
            if all(node in seen for node in next_row):
                found_edge = True

        row_counter += 1
        print(row_counter, column_counter, len(seen), len(graph))
        found_all = len(seen) == len(graph)

    print(coordinates_map)

    return 0
