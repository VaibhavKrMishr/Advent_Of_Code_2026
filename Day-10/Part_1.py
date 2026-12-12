from collections import deque
from math import prod


DIRECTIONS = [
    (0, 1),
    (0, -1),
    (1, 0),
    (-1, 0),
]


def parse_regions(filename="Day-10/input.txt"):
    with open(filename, "r") as f:
        data = f.read().strip()

    return [
        [list(row) for row in region.splitlines()]
        for region in data.split("\n\n")
        if region.strip()
    ]


def get_components(grid):
    rows = len(grid)
    cols = len(grid[0])

    visited = set()
    components = []

    for r in range(rows):
        for c in range(cols):

            if grid[r][c] == '#':
                continue

            if (r, c) in visited:
                continue

            component = []
            queue = deque([(r, c)])
            visited.add((r, c))

            while queue:
                cr, cc = queue.popleft()
                component.append((cr, cc))

                for dr, dc in DIRECTIONS:
                    nr = cr + dr
                    nc = cc + dc

                    if not (0 <= nr < rows and 0 <= nc < cols):
                        continue

                    if grid[nr][nc] == '#':
                        continue

                    if (nr, nc) in visited:
                        continue

                    visited.add((nr, nc))
                    queue.append((nr, nc))

            components.append(component)

    return components


def bfs(grid, start, component):
    allowed = set(component)

    distances = {start: 0}
    queue = deque([start])

    while queue:
        r, c = queue.popleft()

        for dr, dc in DIRECTIONS:
            nr = r + dr
            nc = c + dc
            nxt = (nr, nc)

            if nxt not in allowed:
                continue

            if nxt in distances:
                continue

            distances[nxt] = distances[(r, c)] + 1
            queue.append(nxt)

    return distances


def minimum_assignment(costs):
    n = len(costs)

    if n == 0:
        return 0

    # Hungarian algorithm
    INF = 10**18

    u = [0] * (n + 1)
    v = [0] * (n + 1)
    p = [0] * (n + 1)
    way = [0] * (n + 1)

    for i in range(1, n + 1):
        p[0] = i
        j0 = 0

        minv = [INF] * (n + 1)
        used = [False] * (n + 1)

        while True:
            used[j0] = True
            i0 = p[j0]

            delta = INF
            j1 = 0

            for j in range(1, n + 1):
                if not used[j]:
                    cur = costs[i0 - 1][j - 1] - u[i0] - v[j]

                    if cur < minv[j]:
                        minv[j] = cur
                        way[j] = j0

                    if minv[j] < delta:
                        delta = minv[j]
                        j1 = j

            if delta >= INF:
                raise ValueError("No valid robot-shelter assignment")

            for j in range(n + 1):
                if used[j]:
                    u[p[j]] += delta
                    v[j] -= delta
                else:
                    minv[j] -= delta

            j0 = j1

            if p[j0] == 0:
                break

        while True:
            j1 = way[j0]
            p[j0] = p[j1]
            j0 = j1

            if j0 == 0:
                break

    return -v[0]


def solve_region(grid):
    components = get_components(grid)

    total = 0

    for component in components:
        robots = [
            pos for pos in component
            if grid[pos[0]][pos[1]] == '@'
        ]

        shelters = [
            pos for pos in component
            if grid[pos[0]][pos[1]] == 'S'
        ]

        if not robots and not shelters:
            continue

        if len(robots) != len(shelters):
            raise ValueError(
                f"Component has {len(robots)} robots "
                f"and {len(shelters)} shelters"
            )

        if not robots:
            continue

        costs = []

        for robot in robots:
            distances = bfs(grid, robot, component)

            costs.append([
                distances.get(shelter, 10**18)
                for shelter in shelters
            ])

        total += minimum_assignment(costs)

    return total


def main():
    regions = parse_regions()

    answers = []

    for i, grid in enumerate(regions, 1):
        answer = solve_region(grid)
        answers.append(answer)


    result = prod(answers)

    print("Final answer:", result)


if __name__ == "__main__":
    main()
