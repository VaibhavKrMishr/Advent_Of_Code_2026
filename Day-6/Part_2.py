from collections import deque

graph = {}

# Read graph
with open("Day-6/input.txt") as f:
    for line in f:
        line = line.strip()
        if not line or line.startswith("```"):
            continue

        node, neighbors = line.split("-")
        node = int(node)

        graph.setdefault(node, set())

        for neighbor in neighbors.split(","):
            neighbor = int(neighbor)
            graph[node].add(neighbor)
            graph.setdefault(neighbor, set()).add(node)


def bfs(start):
    distances = {start: 0}
    queue = deque([start])

    while queue:
        current = queue.popleft()

        for neighbor in graph[current]:
            if neighbor not in distances:
                distances[neighbor] = distances[current] + 1
                queue.append(neighbor)

    return distances


corner1 = 1627
corner2 = 704

d1 = bfs(corner1)
d2 = bfs(corner2)


def grid_position(node):
    u = (d1[node] - d2[node] + 40) // 2
    v = (d1[node] + d2[node] - 40) // 2
    return u, v


u1, v1 = grid_position(1)

u, v = grid_position(2026)

x = 47 + u1 - u
y = 30 + v1 - v

print(x, y)
