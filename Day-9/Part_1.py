from collections import deque

with open("Day-9/input.txt") as f:
    grid = [list(line.strip()) for line in f if line.strip()]

H, W = len(grid), len(grid[0])

DIRS = [(-1, 0), (0, 1), (1, 0), (0, -1)]

SHAPES = {
    "|": (1, 0, 1, 0),
    "-": (0, 1, 0, 1),
    "F": (0, 1, 1, 0),
    "7": (0, 0, 1, 1),
    "L": (1, 1, 0, 0),
    "J": (1, 0, 0, 1),
}

COST = {
    "|": 2, "-": 3, "F": 5,
    "7": 7, "L": 11, "J": 13
}

domains = {
    (r, c): (
        {grid[r][c]} if grid[r][c] in SHAPES
        else set(SHAPES)
    )
    for r in range(H)
    for c in range(W)
    if grid[r][c] != "#"
}

def neighbor(pos, d):
    r, c = pos
    dr, dc = DIRS[d]
    nr, nc = r + dr, c + dc

    if 0 <= nr < H and 0 <= nc < W:
        return (nr, nc)
    return None

# Remove impossible connections at edges and obstructions.
for pos in domains:
    for d in range(4):
        n = neighbor(pos, d)

        if n is None or n not in domains:
            domains[pos] = {
                s for s in domains[pos]
                if SHAPES[s][d] == 0
            }

# Arc consistency propagation.
queue = deque(
    (pos, d)
    for pos in domains
    for d in range(4)
    if neighbor(pos, d) in domains
)

while queue:
    a, d = queue.popleft()
    b = neighbor(a, d)
    opposite = (d + 2) % 4

    valid = {
        sa for sa in domains[a]
        if any(
            SHAPES[sa][d] == SHAPES[sb][opposite]
            for sb in domains[b]
        )
    }

    if valid != domains[a]:
        domains[a] = valid

        for nd in range(4):
            n = neighbor(a, nd)

            if n in domains and n != b:
                queue.append((n, (nd + 2) % 4))

# Calculate printing time.
total = 0

for (r, c), possible in domains.items():
    if len(possible) == 1:
        shape = next(iter(possible))
        factor = 1 + r + 1000 * c
        total += COST[shape] * factor

print(total)
