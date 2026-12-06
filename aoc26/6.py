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
    '''Solve part two. Replace with puzzle logic.'''
    # TODO: implement
    return 0
