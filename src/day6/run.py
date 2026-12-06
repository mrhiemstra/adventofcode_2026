from collections import deque
from math import isqrt

import numpy as np


def get_connections(instructions: list[str]) -> dict[int, set[int]]:
    connections: dict[int, set[int]] = {}

    for instruction in instructions:
        parent, children = instruction.split("-")
        parent = int(parent)

        connections.setdefault(parent, set())

        for child in map(int, children.split(",")):
            connections.setdefault(child, set()).add(parent)
            connections[parent].add(child)

    return connections


def bfs(connections: dict[int, set[int]], start: int) -> dict[int, int]:
    distances = {start: 0}
    queue = deque([start])

    while queue:
        current = queue.popleft()
        distance = distances[current] + 1

        for neighbor in connections[current]:
            if neighbor not in distances:
                distances[neighbor] = distance
                queue.append(neighbor)

    return distances


def create_matrix(connections: dict[int, set[int]]) -> dict[tuple[int, int], int]:
    max_dim = isqrt(len(connections))

    # Find corners, pick arb corner
    corners = [node for node, neighbors in connections.items() if len(neighbors) == 2]
    corner = corners[0]

    distances = bfs(connections, corner)
    opposite = max(corners, key=lambda k: distances[k])

    adjacent_a, adjacent_b = set(corners) - {corner, opposite}

    distances_a = bfs(connections, adjacent_a)
    distances_b = bfs(connections, adjacent_b)

    matrix = {
        (
            (distances[node] + distances_a[node] - max_dim + 1) // 2,
            (distances[node] + distances_b[node] - max_dim + 1) // 2,
        ): node
        for node in connections
    }

    return matrix


def get_matrix(instructions: list[str]) -> dict[tuple[int, int], int]:
    connections = get_connections([line for line in instructions if line.strip()])
    matrix = create_matrix(connections)

    return matrix


def part_a(input: list[str]) -> int:
    matrix = get_matrix(input)
    center = isqrt(len(matrix)) // 2

    return matrix[(center, center)]


def part_b(input: list[str]) -> tuple[int, int]:
    matrix = get_matrix(input)

    positions = {node: position for position, node in matrix.items()}

    p1, p2, p3, p = np.asarray([positions[i] for i in (1, 2, 3, 2026)])

    a, b = p2 - p1, p3 - p1
    v = p - p1

    t1, t2, t3 = np.asarray([[47, 30], [29, 59], [56, 35]])
    ta, tb = t2 - t1, t3 - t1

    det = np.linalg.det([a, b])
    alpha, beta = np.linalg.det([[v, b], [a, v]]) / det

    x, y = t1 + alpha * ta + beta * tb

    return round(x), round(y)


if __name__ == "__main__":
    with open(__file__.replace("run.py", "input.txt"), "r") as f:
        input = f.read().split("\n")

    print(f"part_a: {part_a(input)}")
    print(f"part_b: {part_b(input)}")
