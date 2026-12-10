from collections import deque

graph = {}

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


best_node = None
best_distance = float("inf")

for node in graph:
    distances = bfs(node)

    eccentricity = max(distances.values())

    if eccentricity < best_distance:
        best_distance = eccentricity
        best_node = node

print("Center light:", best_node)
