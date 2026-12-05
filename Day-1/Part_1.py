from collections import Counter
from math import prod

with open("Day-1/input.txt") as f:
    numbs = list(map(int, f.read().split()))

top_3 = Counter(numbs).most_common(3)

print("Three Most common Numbers: ", top_3)
print("There Product: ", prod(n for n,count in top_3))