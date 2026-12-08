import re

def apply(n, button):
    if button.isdigit():
        return int(str(n) + button) if n != 0 else int(button)

    if button.startswith("*"):
        return n * int(button[1:])

    if button.startswith("/"):
        return n // int(button[1:])

    if "->" in button:
        a, b = button.split("->")
        return int(str(n).replace(a, b))

    if button == "oct":
        return int(oct(n)[2:])

    if button == "bksp":
        return n // 10

with open("Day-5/input.txt", "r") as f:
    text = f.read()

buttons = re.findall(r'\[([^\]]+)\]', text)

reachable = {0}
current = {0}

for _ in range(3):
    next_values = set()

    for n in current:
        for button in buttons:
            next_values.add(apply(n, button))

    reachable.update(next_values)
    current = next_values

print(sum(reachable))
