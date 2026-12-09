from pathlib import Path

program = Path("Day3_input.txt").read_text(encoding="utf-8").strip().splitlines()
program = [list(line) for line in program]

max_row = len(program)
max_col = len(program[0])
squares = 0
for r, row in enumerate(program):
    for c, cell in enumerate(row):
        if cell == "#":
            range = 0
            while True:
                range += 1

                if r + range >= max_row or c + range >= max_col:
                    break

                right = program[r][c + range]
                bottom = program[r + range][c]
                diagonal = program[r + range][c + range]
                if right == "#" and bottom == "#" and diagonal == "#":
                    squares += 1

print(squares)
