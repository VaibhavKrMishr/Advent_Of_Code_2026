from collections import Counter
from math import prod

with open("Day-1/input.txt") as f:
    numbs = list(map(int, f.read().split()))

least_3 = Counter(numbs).most_common()[:-4:-1]

print("Three Most common Numbers: ", least_3)
print("There Product: ", prod(n for n,count in least_3))