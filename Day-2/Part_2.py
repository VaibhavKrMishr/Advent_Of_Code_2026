
from pathlib import Path
from collections import Counter

with open("Day-2/input.txt") as f:
    program = f.read().strip()

colors = "roygbv"
freq = Counter(program)

current = 0
total_distance = 0 

while freq:
    best_color = None
    best_distance = -1

    for color in colors:
        if freq[color] > 0:
            target = colors.index(color)

            distance = (target - current) % 6

            if distance == 0:
                distance = 6

            if distance > best_distance:
                best_distance = distance
                best_color = color

    total_distance += best_distance
    current = colors.index(best_color)

    freq[best_color] -= 1

    if freq[best_color] == 0:
        del freq[best_color]

print("Maximum Distance:", total_distance)
