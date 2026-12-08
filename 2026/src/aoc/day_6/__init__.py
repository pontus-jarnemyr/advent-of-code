import networkx as nx
import itertools
import typer
from aoc.shared import *


app = typer.Typer()


class Coordinate:
    def __init__(self, x: int, y: int):
        self.x = x
        self.y = y

    def __eq__(self, other: object) -> bool:
        if isinstance(other, Coordinate):
            return self.x == other.x and self.y == other.y
        return False

    def __repr__(self) -> str:
        return f"({self.x}, {self.y})"

    def __iadd__(self, other: object):
        if isinstance(other, Coordinate):
            self.y += other.y
        elif isinstance(other, int):
            self.y += other
        else:
            raise ValueError("What is going on")
        return self


@app.command()
def day_6(
    input_file: input_file_option,
    verbose: verbose_option = False,
    part: part_option = Part.BOTH
):
    with open(input_file, "r", encoding="utf-8") as f:
        content = f.read().strip()

    if part.ONE in part.active_parts:
        print(solve_part_one(content))
    if part.TWO in part.active_parts:
        solve_part_two(content)


def solve_part_one(input_data: str) -> int:
    # I got tired and had to use an external package :(
    graph = nx.Graph()

    for l in input_data.splitlines():
        node, edges_str = l.split("-")
        edges: list[str] = edges_str.split(",")
        graph.add_node(node)
        for e in edges:
            graph.add_edge(node, e)
    return nx.center(graph, usebounds=True)


def solve_part_two(input_data: str) -> int:
    print("Part two")
