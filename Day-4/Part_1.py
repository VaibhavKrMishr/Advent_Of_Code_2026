def minimum_instructions(barcode):
    n = len(barcode)

    for period in range(1, n + 1):
        pattern = ['?'] * period
        valid = True

        for i, color in enumerate(barcode):
            if color == '?':
                continue

            pos = i % period

            if pattern[pos] == '?':
                pattern[pos] = color
            elif pattern[pos] != color:
                valid = False
                break

        if valid:
            return period

    return n


def main():
    total = 0

    with open("Day-4/input.txt", "r") as file:
        for line in file:
            barcode = line.strip()

            if barcode:
                total += minimum_instructions(barcode)

    print(total)


if __name__ == "__main__":
    main()
