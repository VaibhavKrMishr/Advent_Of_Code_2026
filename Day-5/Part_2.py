import re
from collections import deque

LIMIT = 9999

def apply(n, button):
    if button.isdigit():
        result = int(str(n) + button) if n != 0 else int(button)

    elif button.startswith("*"):
        result = n * int(button[1:])

    elif button.startswith("/"):
        result = n // int(button[1:])

    elif "->" in button:
        a, b = button.split("->")
        result = int(str(n).replace(a, b))

    elif button == "oct":
        result = int(oct(n)[2:])

    elif button == "bksp":
        result = n // 10

    else:
        return n

    return result if result <= LIMIT else n

with open("Day-5/input.txt", "r") as f:
    text = f.read()

buttons = re.findall(r'\[([^\]]+)\]', text)

visited = {0}
queue = deque([0])

while queue:
    n = queue.popleft()

    for button in buttons:
        new_n = apply(n, button)

        if new_n not in visited:
            visited.add(new_n)
            queue.append(new_n)

print(sum(visited))
