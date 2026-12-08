def count_squares(grid):
    rows = len(grid)
    cols = len(grid[0])

    count = 0

    for r in range(rows):
        for c in range(cols):

            if grid[r][c] != '#':
                continue

            for side in range(1, min(rows - r, cols - c)):

                if (grid[r][c + side] == '#' and
                    grid[r + side][c] == '#' and
                    grid[r + side][c + side] == '#'):

                    count += 1

    return count


def main():
    with open("Day-3/input.txt", "r") as file:
        grid = [line.strip() for line in file if line.strip()]

    result = count_squares(grid)

    print(result)


if __name__ == "__main__":
    main()