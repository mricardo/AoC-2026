from pathlib import Path

program = Path("Day2_input.txt").read_text(encoding="utf-8").strip()

waypoints = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
max_len = len(waypoints) 

position = 0
distance = 0

for instruction in program:
    new_position = waypoints[instruction]

    distance += (new_position - position - 1) % max_len + 1

    position = new_position

print(distance)

    
