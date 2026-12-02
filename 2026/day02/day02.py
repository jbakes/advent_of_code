from pathlib import Path


day = '02'
is_sample = False

input_name = "sample_input.txt" if is_sample else "input.txt"
with Path(__file__).with_name(input_name).open(encoding="utf-8") as file:
    lines = file.readlines()

program = lines[0].strip()

waypoints = 'roygbv'

def distance_to_waypoint(c1, c2):
    if c1 == c2:
        return 6
    idx1 = waypoints.index(c1)
    idx2 = waypoints.index(c2)
    return (idx2 - idx1) % len(waypoints)

current = 'r'
dist = 0
for i in range(len(program)):
    next = program[i]
    dist += distance_to_waypoint(current, next)
    current = next

print(f"Day {day} Part 1: {dist}")

# Part 2
# 105 characters, no y's
dist = len(program) * 6 - 5

print(f"Day {day} Part 2: {dist}")