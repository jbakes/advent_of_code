day = '06'
is_sample = False

if is_sample:
    with open("2024/day{}/sample_input.txt".format(day), "r") as file:
        lines = file.readlines()
else:
    with open("2024/day{}/input.txt".format(day), "r") as file:
        lines = file.readlines()

obstacles = []
for row_idx, line in enumerate(lines):
    for col_idx, char in enumerate(line.strip()):
        if char == '#':
            obstacles.append((row_idx, col_idx))
        if char == '^':
            start = (row_idx, col_idx)

visited = set()
visited.add(start)

visited_with_direction = set()
visited_with_direction.add((start, (0, -1)))  # Start with the initial direction 

current = start
directions = [(-1, 0), (0, 1), (1, 0), (0, -1)]  # up, right, down, left
cur_dir = directions[0]  # start by moving up

while True:
    next_pos = (current[0] + cur_dir[0], current[1] + cur_dir[1])
   
    if not (0 <= next_pos[0] < len(lines) and
        0 <= next_pos[1] < len(lines[next_pos[0]].strip())):
        break  # Out of bounds
    if next_pos not in obstacles:
        visited.add(next_pos)
        visited_with_direction.add((next_pos, cur_dir))
        current = next_pos
    else:
        cur_dir = directions[(directions.index(cur_dir) + 1) % len(directions)]

def has_loop(loc, dir, obs):
    loc_and_dirs = set()
    loc_and_dirs.add((loc, dir))
    while True:
        next_loc = (loc[0] + dir[0], loc[1] + dir[1])
        if (next_loc, dir) in loc_and_dirs:
            # print(f"Loop detected at location {next_loc} with direction {dir}")
            return True
        if not (0 <= next_loc[0] < len(lines) and
            0 <= next_loc[1] < len(lines[next_loc[0]].strip())):
            return False  # Out of bounds
        if next_loc not in obs:
            loc_and_dirs.add((next_loc, dir))
            loc = next_loc
        else:
            dir = directions[(directions.index(dir) + 1) % len(directions)]

num_loops = 0

for location in visited:
    if has_loop(start, (-1, 0), obstacles + [location]):
        # print(location, " causes a loop")
        num_loops += 1
# print(f"Number of reachable positions: {len(visited)}")
# print("Reachable positions:", visited)

print(num_loops)