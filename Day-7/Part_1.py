import re

def solve(data):
    locations = {}
    instructions = []

    for line in data.strip().splitlines():
        if " is at " in line:
            name = line.split(" is ")[0]
            x, y = map(int, re.findall(r"-?\d+", line))
            locations[name] = (x, y)

        elif " is between " in line:
            name, refs = line.split(" is between ")
            a, b = refs.split(" and ")
            instructions.append((name, "between", a, b))

        else:
            m = re.match(r"(\w+) is ([+-]\d+),([+-]\d+) from (\w+)", line)
            if m:
                name, dx, dy, ref = m.groups()
                instructions.append((name, "offset", ref, int(dx), int(dy)))

    while "SHOVEL" not in locations:
        for ins in instructions:
            name = ins[0]
            if name in locations:
                continue

            if ins[1] == "offset":
                _, _, ref, dx, dy = ins
                if ref in locations:
                    x, y = locations[ref]
                    locations[name] = (x + dx, y + dy)

            else:
                _, _, a, b = ins
                if a in locations and b in locations:
                    x1, y1 = locations[a]
                    x2, y2 = locations[b]
                    locations[name] = ((x1 + x2) // 2, (y1 + y2) // 2)

    print(*locations["SHOVEL"], sep=",")


with open("Day-7/input.txt") as f:
    solve(f.read())