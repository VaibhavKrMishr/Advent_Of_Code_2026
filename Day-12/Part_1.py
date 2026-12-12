from collections import deque
import heapq
import re
import sys


def parse_input(text: str):
    rooms = {}
    for block in re.split(r'Room "', text.strip())[1:]:
        name = block[0]
        parts = [p.strip().splitlines() for p in block.split(":", 1)[1].strip().split("\n\n")]
        rooms[name] = (parts[0], parts[1])  # (recursive_grid, mundane_grid)
    return rooms


def mundane_distances(grid: list[str]) -> dict[tuple[str, str], int]:
    H, W = len(grid), len(grid[0])
    openings = {}
    for c in range(W):
        if grid[0][c] == ".":
            openings["N"] = (0, c)
        if grid[H - 1][c] == ".":
            openings["S"] = (H - 1, c)
    for r in range(H):
        if grid[r][0] == ".":
            openings["W"] = (r, 0)
        if grid[r][W - 1] == ".":
            openings["E"] = (r, W - 1)

    dists = {}
    for s_side, start in openings.items():
        q = deque([(start[0], start[1], 0)])
        vis = {start}
        while q:
            r, c, d = q.popleft()
            for t_side, target in openings.items():
                if (r, c) == target:
                    dists[(s_side, t_side)] = d
            for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                nr, nc = r + dr, c + dc
                if 0 <= nr < H and 0 <= nc < W and grid[nr][nc] == "." and (nr, nc) not in vis:
                    vis.add((nr, nc))
                    q.append((nr, nc, d + 1))
    return dists


def run_dijkstra(rec: list[str], cur_dists: dict, starts: list[tuple[int, int, str]]) -> dict:
    R = len(rec)
    INF = 10**18
    dist = {s: 0 for s in starts}
    pq = [(0, s) for s in starts]
    heapq.heapify(pq)

    while pq:
        d, (r, c, side) = heapq.heappop(pq)
        if d > dist[(r, c, side)]:
            continue
        ch = rec[r][c]

        for nside in "NSWE":
            if (side, nside) in cur_dists[ch]:
                nd = d + cur_dists[ch][(side, nside)]
                nxt = (r, c, nside)
                if nd < dist.get(nxt, INF):
                    dist[nxt] = nd
                    heapq.heappush(pq, (nd, nxt))

        if side == "N" and r > 0:
            nxt = (r - 1, c, "S")
            if d + 1 < dist.get(nxt, INF):
                dist[nxt] = d + 1
                heapq.heappush(pq, (d + 1, nxt))
        elif side == "S" and r < R - 1:
            nxt = (r + 1, c, "N")
            if d + 1 < dist.get(nxt, INF):
                dist[nxt] = d + 1
                heapq.heappush(pq, (d + 1, nxt))
        elif side == "W" and c > 0:
            nxt = (r, c - 1, "E")
            if d + 1 < dist.get(nxt, INF):
                dist[nxt] = d + 1
                heapq.heappush(pq, (d + 1, nxt))
        elif side == "E" and c < R - 1:
            nxt = (r, c + 1, "W")
            if d + 1 < dist.get(nxt, INF):
                dist[nxt] = d + 1
                heapq.heappush(pq, (d + 1, nxt))

    return dist


def solve(text: str, expansions: int = 8) -> int:
    rooms = parse_input(text)
    cur_dists = {name: mundane_distances(mun) for name, (_, mun) in rooms.items()}

    for _ in range(expansions):
        next_dists = {}
        for name, (rec, _) in rooms.items():
            R = len(rec)
            mid = R // 2
            ports = {
                "N": (0, mid, "N"),
                "S": (R - 1, mid, "S"),
                "W": (mid, 0, "W"),
                "E": (mid, R - 1, "E"),
            }
            dmap = {}
            for s_side, s_node in ports.items():
                dist = run_dijkstra(rec, cur_dists, [s_node])
                for t_side, t_node in ports.items():
                    if t_node in dist:
                        dmap[(s_side, t_side)] = dist[t_node]
            next_dists[name] = dmap
        cur_dists = next_dists

    rec_T = rooms["T"][0]
    R = len(rec_T)
    starts = [(r, 0, "W") for r in range(R)]
    dist = run_dijkstra(rec_T, cur_dists, starts)
    return min(dist[(r, R - 1, "E")] for r in range(R) if (r, R - 1, "E") in dist)


def main():
    filename = sys.argv[1] if len(sys.argv) > 1 else "Day-12/input.txt"
    with open(filename, "r", encoding="utf-8") as f:
        text = f.read()

    print(solve(text, expansions=8))


if __name__ == "__main__":
    main()