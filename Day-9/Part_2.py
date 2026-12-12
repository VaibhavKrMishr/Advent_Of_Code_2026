from pathlib import Path
from ortools.sat.python import cp_model

SHAPES = {
    "|": (0, 2), "-": (1, 3), "F": (1, 2),
    "7": (2, 3), "L": (0, 1), "J": (0, 3),
}
COST = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
DIRS = [(-1, 0), (0, 1), (1, 0), (0, -1)]


def solve(grid):
    R, C = len(grid), len(grid[0])
    cells = {(r, c) for r in range(R) for c in range(C)
             if grid[r][c] != "#"}

    model = cp_model.CpModel()

    x = {}
    for r, c in cells:
        allowed = [grid[r][c]] if grid[r][c] in SHAPES else SHAPES
        for s in allowed:
            x[r, c, s] = model.NewBoolVar(f"x_{r}_{c}_{s}")
        model.AddExactlyOne(x[r, c, s] for s in allowed)

    edges = {}
    for r, c in cells:
        for dr, dc in DIRS[:2]:  # East and South are enough.
            q = (r + dr, c + dc)
            if q in cells:
                edges[(r, c), q] = model.NewBoolVar(
                    f"e_{r}_{c}_{q[0]}_{q[1]}"
                )

    for r, c in cells:
        for d, (dr, dc) in enumerate(DIRS):
            q = (r + dr, c + dc)
            connected = sum(
                x[r, c, s] for s in SHAPES
                if (r, c, s) in x and d in SHAPES[s]
            )

            if q not in cells:
                model.Add(connected == 0)
            else:
                edge = edges.get(((r, c), q))
                if edge is None:
                    edge = edges[q, (r, c)]
                model.Add(connected == edge)

    model.Minimize(sum(
        COST[s] * (1 + r + 1000 * c) * var
        for (r, c, s), var in x.items()
    ))

    solver = cp_model.CpSolver()
    solver.parameters.num_search_workers = 8

    iteration = 0
    while True:
        iteration += 1
        status = solver.Solve(model)

        if status == cp_model.INFEASIBLE:
            raise ValueError("No valid single-loop solution exists")
        if status != cp_model.OPTIMAL:
            raise RuntimeError(
                f"Solver did not prove optimality: {solver.StatusName(status)}"
            )

        adj = {p: [] for p in cells}
        for (u, v), edge in edges.items():
            if solver.Value(edge):
                adj[u].append(v)
                adj[v].append(u)

        seen = set()
        components = []

        for start in cells:
            if start in seen:
                continue
            stack = [start]
            seen.add(start)
            component = set()

            while stack:
                p = stack.pop()
                component.add(p)
                for q in adj[p]:
                    if q not in seen:
                        seen.add(q)
                        stack.append(q)

            components.append(component)

        if len(components) == 1:
            return solver.ObjectiveValue()

        for component in components:
            boundary = [
                edge for (u, v), edge in edges.items()
                if (u in component) != (v in component)
            ]
            model.Add(sum(boundary) >= 2)


if __name__ == "__main__":
    path = Path(__file__).with_name("input.txt")
    grid = [line.strip() for line in path.read_text().splitlines()
            if line.strip()]

    if not grid or len({len(row) for row in grid}) != 1:
        raise ValueError("Invalid grid")

    print(int(solve(grid)))
