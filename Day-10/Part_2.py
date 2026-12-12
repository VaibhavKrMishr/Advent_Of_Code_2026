from collections import deque
import heapq
from math import prod
import sys

DIRS = [(-1, 0), (1, 0), (0, -1), (0, 1)]  # U, D, L, R


def parse_region(grid: list[str]):
    H, W = len(grid), len(grid[0])
    robots = [
        (r, c)
        for r in range(H)
        for c in range(W)
        if grid[r][c] == "@"
    ]

    comps = []
    for start in robots:
        nodes = [start]
        node_to_id = {start: 0}
        q = deque([start])
        while q:
            r, c = q.popleft()
            for dr, dc in DIRS:
                nr, nc = r + dr, c + dc
                if 0 <= nr < H and 0 <= nc < W and grid[nr][nc] != "#":
                    if (nr, nc) not in node_to_id:
                        node_to_id[(nr, nc)] = len(nodes)
                        nodes.append((nr, nc))
                        q.append((nr, nc))

        goal = next(nid for nid, (r, c) in enumerate(nodes) if grid[r][c] == "S")

        trans = [
            tuple(node_to_id.get((r + dr, c + dc), node_to_id[(r, c)]) for dr, dc in DIRS)
            for r, c in nodes
        ]

        dist = [-1] * len(nodes)
        dist[goal] = 0
        q = deque([goal])
        while q:
            u = q.popleft()
            for v in trans[u]:
                if dist[v] == -1:
                    dist[v] = dist[u] + 1
                    q.append(v)

        comps.append((len(nodes), 0, goal, trans, dist))

    return comps


def build_pair_heuristic(comps):
    K = len(comps)
    rev_trans = []
    for n, _, _, trans, _ in comps:
        rt = [[[] for _ in range(n)] for _ in range(4)]
        for u in range(n):
            for d in range(4):
                rt[d][trans[u][d]].append(u)
        rev_trans.append(rt)

    INF = 10**9
    pair_dist = {}
    for i in range(K):
        ni, _, gi, _, _ = comps[i]
        rti = rev_trans[i]
        for j in range(i + 1, K):
            nj, _, gj, _, _ = comps[j]
            rtj = rev_trans[j]
            dp = [[INF] * nj for _ in range(ni)]
            dp[gi][gj] = 0
            q = deque([(gi, gj)])
            while q:
                vi, vj = q.popleft()
                nd = dp[vi][vj] + 1
                for d in range(4):
                    for ui in rti[d][vi]:
                        for uj in rtj[d][vj]:
                            if dp[ui][uj] == INF:
                                dp[ui][uj] = nd
                                q.append((ui, uj))
            pair_dist[(i, j)] = dp
    return pair_dist


def solve_region(comps) -> int:
    K = len(comps)
    start = tuple(c[1] for c in comps)
    goal = tuple(c[2] for c in comps)
    trans_list = [c[3] for c in comps]
    dist_list = [c[4] for c in comps]

    if K > 2:
        pair_dist = build_pair_heuristic(comps)
        pairs = list(pair_dist.keys())
        h = lambda state: max(pair_dist[(i, j)][state[i]][state[j]] for i, j in pairs)
    else:
        h = lambda state: max(dist_list[i][state[i]] for i in range(K))

    pq = [(h(start), 0, start)]
    g_score = {start: 0}

    while pq:
        _, g, state = heapq.heappop(pq)
        if g > g_score[state]:
            continue
        if state == goal:
            return g

        ng = g + 1
        for d in range(4):
            nstate = tuple(trans_list[i][state[i]][d] for i in range(K))
            if nstate == state:
                continue
            prev = g_score.get(nstate)
            if prev is None or ng < prev:
                g_score[nstate] = ng
                nh = h(nstate)
                if nh < 10**8:
                    heapq.heappush(pq, (ng + nh, ng, nstate))

    raise ValueError("No valid broadcast sequence found.")


def main():
    filename = sys.argv[1] if len(sys.argv) > 1 else "Day-10/input.txt"
    with open(filename, "r", encoding="utf-8") as f:
        raw = f.read().strip()

    regions = [block.splitlines() for block in raw.split("\n\n")]
    counts = [solve_region(parse_region(grid)) for grid in regions]

    print(f"\n {prod(counts)}")


if __name__ == "__main__":
    main()