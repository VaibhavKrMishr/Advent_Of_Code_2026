from pathlib import Path

with open("Day-2/input.txt") as f:
    program = f.read().strip()

colors = "roygbv"

current = 0
total_distance = 0

for instruction in program:
    target = colors.index(instruction)

    distance = (target - current) % 6

    if distance == 0:
        distance = 6

    total_distance += distance
    current = target

print("Total Distance:", total_distance)
