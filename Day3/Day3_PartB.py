from pathlib import Path

program = Path("Day3_input.txt").read_text(encoding="utf-8").strip().splitlines()
program = [list(line) for line in program]

max_row = len(program)
max_col = len(program[0])

trees = {
    (x, y)
    for x in range(max_row)
    for y in range(max_col)
    if program[x][y] == '#'
}

squares = set()

for p1 in trees:
    for p2 in trees:
        if p1 != p2:
            x1, y1 = p1
            x2, y2 = p2

            dx = x2 - x1
            dy = y2 - y1

            p3 = (x1 - dy, y1 + dx)
            p4 = (x2 - dy, y2 + dx)

            if p3 in trees and p4 in trees:
                squares.add(tuple(sorted((p1, p2, p3, p4))))

print(len(squares))