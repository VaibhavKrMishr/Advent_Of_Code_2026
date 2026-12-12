import re

with open("Day-8/input.txt") as f:
    lines = f.readlines()

seed = re.search(r"Seed:\s*(\w+)", lines[0]).group(1)
password_start = int(re.search(r"Password start:\s*(\d+)", lines[1]).group(1))
password_length = int(re.search(r"Password length:\s*(\d+)", lines[2]).group(1))

s = seed
step = 1

while len(s) < password_start + password_length - 1:
    s += s[step - 1:step - 1 + step][::-1]
    step += 1

print(s[password_start - 1:password_start - 1 + password_length])