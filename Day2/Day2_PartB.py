from pathlib import Path

WAYPOINTS = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
order = ["r", "v", "b", "g", "y", "o"]
rank = {ch: i for i, ch in enumerate(order)}
program = Path("Day2_input.txt").read_text(encoding="utf-8").strip() 

program = sorted(program, key=lambda ch: rank.get(ch))

max_len = len(WAYPOINTS) 

position = 0
distance = 0

for instruction in program:
    new_position = WAYPOINTS[instruction]

    distance += (new_position - position - 1) % max_len + 1

    position = new_position

print(distance)