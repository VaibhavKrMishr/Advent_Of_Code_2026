def count_squares(grid):
    rows = len(grid)
    cols = len(grid[0])

    count = 0

    for r in range(rows):
        for c in range(cols):

            if grid[r][c] != '#':
                continue

            for dr in range(-rows + 1, rows):
                for dc in range(-cols + 1, cols):

                    if dr == 0 and dc == 0:
                        continue

                    r1, c1 = r + dr, c + dc
                    r2, c2 = r - dc, c + dr
                    r3, c3 = r + dr - dc, c + dc + dr

                    if not (
                        0 <= r1 < rows and 0 <= c1 < cols and
                        0 <= r2 < rows and 0 <= c2 < cols and
                        0 <= r3 < rows and 0 <= c3 < cols
                    ):
                        continue

                    if (grid[r1][c1] == '#' and
                        grid[r2][c2] == '#' and
                        grid[r3][c3] == '#'):

                        count += 1

    return count // 4


def main():
    with open("Day-3/input.txt", "r") as file:
        grid = [line.strip() for line in file if line.strip()]

    print(count_squares(grid))


if __name__ == "__main__":
    main()