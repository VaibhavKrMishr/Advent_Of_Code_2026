import re
import numpy as np
from scipy.sparse import lil_matrix
from scipy.sparse.linalg import lsqr

with open("Day-7/input.txt") as f:
    lines = [line.strip() for line in f if line.strip()]

instructions = []
names = set()

for line in lines:
    m = re.fullmatch(r"(\w+) is at (-?\d+),(-?\d+)", line)
    if m:
        name, x, y = m.groups()
        instructions.append(("at", name, int(x), int(y)))
        names.add(name)
        continue

    m = re.fullmatch(r"(\w+) is ([+-]?\d+),([+-]?\d+) from (\w+)", line)
    if m:
        name, dx, dy, ref = m.groups()
        instructions.append(("offset", name, int(dx), int(dy), ref))
        names.update([name, ref])
        continue

    m = re.fullmatch(r"(\w+) is between (\w+) and (\w+)", line)
    if m:
        name, a, b = m.groups()
        instructions.append(("mid", name, a, b))
        names.update([name, a, b])
        continue

    raise ValueError(f"Cannot parse: {line}")

names = sorted(names)
idx = {name: i for i, name in enumerate(names)}
n = len(names)

def solve(axis):
    A = lil_matrix((len(instructions), n), dtype=float)
    b = np.zeros(len(instructions))

    for row, instruction in enumerate(instructions):
        kind = instruction[0]

        if kind == "at":
            _, name, x, y = instruction
            A[row, idx[name]] = 1
            b[row] = x if axis == 0 else y

        elif kind == "offset":
            _, name, dx, dy, ref = instruction
            A[row, idx[name]] = 1
            A[row, idx[ref]] = -1
            b[row] = dx if axis == 0 else dy

        else:
            _, name, a, c = instruction
            A[row, idx[name]] = 2
            A[row, idx[a]] = -1
            A[row, idx[c]] = -1

    return lsqr(A.tocsr(), b, atol=1e-12, btol=1e-12)[0]

xs = solve(0)
ys = solve(1)

print(f"{round(xs[idx['X']])},{round(ys[idx['X']])}")