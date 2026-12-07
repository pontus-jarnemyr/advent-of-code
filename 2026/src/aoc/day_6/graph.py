from __future__ import annotations


class Node:
    def __init__(self, name: str):
        self.name = name
        self.edges: list[Edge] = []

    def __repr__(self) -> str:
        return f"Node({self.name})"

    def __eq__(self, other: object) -> bool:
        if isinstance(other, Node):
            return self.name == other.name
        if isinstance(other, str):
            return self.name == other
        return False

    def connect(self, other: Node) -> Edge:
        edge = Edge(self, other)
        self.edges.append(edge)
        other.edges.append(edge)
        return edge

    def neighbors(self) -> list[Edge]:
        return [e.other(self) for e in self.edges]


class Edge:
    def __init__(self, from_node: Node, to_node: Node) -> None:
        self._from: Node = from_node
        self._to: Node = to_node

    def __repr__(self) -> str:
        return f"Edge({self._from} <-> {self._to})"

    def other(self, node: Node) -> Node:
        if node == self._from:
            return self._to
        elif node == self._to:
            return self._from
        raise ValueError("Node not part of edge")


class Graph:
    """Represents an undirected graph"""

    def __init__(self) -> None:
        self._nodes: list[Node] = []
        self._edges: list[Edge] = []

    def add_node(self, name: str) -> Node:
        try:
            return self._nodes[self._nodes.index(name)]
        except ValueError:
            node = Node(name)
            self._nodes.append(node)
            return node

    def add_edge(self, node1: Node, node2: Node) -> Edge:
        edge = Edge(node1, node2)
        self._edges.append(edge)
        node1.edges.append(edge)
        node2.edges.append(edge)
        return edge

