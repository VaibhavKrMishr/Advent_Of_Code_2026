import sys


def run_program(lines: list[str], acc: int = 2026) -> int:
    for line in lines:
        line = line.strip()
        if not line:
            continue

        if " if " in line:
            expr, cond = line.split(" if ", 1)
            _, op, y = cond.split()
            y = int(y)
            if (op == "<" and not (acc < y)) or (op == ">" and not (acc > y)):
                continue
        else:
            expr = line

        tokens = expr.split()
        if tokens[3] == "+":
            acc = acc + int(tokens[4])
        else:  # tokens[3] == "-"
            acc = int(tokens[2]) - acc

    return acc


def main():
    filename = sys.argv[1] if len(sys.argv) > 1 else "Day-11/input.txt"
    with open(filename, "r", encoding="utf-8") as f:
        lines = f.readlines()

    print(run_program(lines, acc=2026))


if __name__ == "__main__":
    main()