def minimum_instructions(barcode):
    n = len(barcode)

    for period in range(1, n + 1):
        pattern = [0] * period
        valid = True

        for i, color in enumerate(barcode):
            if color == '?':
                continue

            pos = i % period
            bit = 1 << "roygbv".index(color)

            pattern[pos] |= bit

            if pattern[pos] & (pattern[pos] - 1):
                valid = False
                break

        if valid:
            return period

    return n


def main():
    with open("Day-4/input.txt", "r") as file:
        barcode = file.read().replace('\n', '').replace('\r', '')

    result = minimum_instructions(barcode)

    print(result)


if __name__ == "__main__":
    main()
