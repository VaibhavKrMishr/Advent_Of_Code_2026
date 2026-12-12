import re
from math import isqrt

with open("Day-8/input.txt") as f:
    data = f.read()

seed = re.search(r"Seed:\s*(\w+)", data).group(1)
password_start = int(
    re.search(r"Password start:\s*(\d+)", data).group(1)
) + 100_000_000_000_000
password_length = int(
    re.search(r"Password length:\s*(\d+)", data).group(1)
)

seed_len = len(seed)

def get_char(pos):
    while pos > seed_len:
        # Find the smallest step n where the string reaches pos
        target = pos - seed_len
        n = (isqrt(1 + 8 * target) - 1) // 2

        if n * (n + 1) // 2 < target:
            n += 1

        previous_length = seed_len + n * (n - 1) // 2

        # Map the appended character back to the previous string
        pos = 2 * n - (pos - previous_length)

    return seed[pos - 1]


password = "".join(
    get_char(password_start + i)
    for i in range(password_length)
)

print(password)