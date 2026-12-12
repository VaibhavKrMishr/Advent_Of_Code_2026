import sys


def merge_intervals(intervals: list[tuple[int, int]]) -> list[tuple[int, int]]:
    if not intervals:
        return []
    intervals.sort()
    merged = [intervals[0]]
    for lo, hi in intervals[1:]:
        if lo <= merged[-1][1] + 1:
            if hi > merged[-1][1]:
                merged[-1] = (merged[-1][0], hi)
        else:
            merged.append((lo, hi))
    return merged


def solve_part2(lines: list[str], target: int = 2026) -> int:
    instructions = []
    for line in lines:
        line = line.strip()
        if not line:
            continue
        if " if " in line:
            expr, cond = line.split(" if ", 1)
            _, cmp_op, y_str = cond.split()
            y = int(y_str)
        else:
            expr = line
            cmp_op, y = None, None

        tokens = expr.split()
        if tokens[3] == "+":
            op, x = "+", int(tokens[4])
        else:
            op, x = "-", int(tokens[2])
        instructions.append((op, x, cmp_op, y))

    intervals = [(target, target)]

    for op, x, cmp_op, y in reversed(instructions):
        new_intervals = []
        for lo, hi in intervals:
            if op == "+":
                t_lo, t_hi = lo - x, hi - x
            else:
                t_lo, t_hi = x - hi, x - lo

            if cmp_op is None:
                new_intervals.append((t_lo, t_hi))
            elif cmp_op == "<":
                # Branch 1: acc <= y - 1 (instruction ran)
                b1_hi = min(t_hi, y - 1)
                if t_lo <= b1_hi:
                    new_intervals.append((t_lo, b1_hi))
                # Branch 2: acc >= y (instruction skipped)
                b2_lo = max(lo, y)
                if b2_lo <= hi:
                    new_intervals.append((b2_lo, hi))
            else:  # cmp_op == ">"
                # Branch 1: acc >= y + 1 (instruction ran)
                b1_lo = max(t_lo, y + 1)
                if b1_lo <= t_hi:
                    new_intervals.append((b1_lo, t_hi))
                # Branch 2: acc <= y (instruction skipped)
                b2_hi = min(hi, y)
                if lo <= b2_hi:
                    new_intervals.append((lo, b2_hi))

        intervals = merge_intervals(new_intervals)

    return sum(hi - lo + 1 for lo, hi in intervals)


def main():
    filename = sys.argv[1] if len(sys.argv) > 1 else "Day-11/input.txt"
    with open(filename, "r", encoding="utf-8") as f:
        lines = f.readlines()

    print(solve_part2(lines, target=2026))


if __name__ == "__main__":
    main()