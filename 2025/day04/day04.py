day = '04'
is_sample = False

if is_sample:
    with open("2025/day{}/sample_input.txt".format(day), "r") as file:
        lines = file.readlines()
else:
    with open("2025/day{}/input.txt".format(day), "r") as file:
        lines = file.readlines()

rolls = set()
for i, line in enumerate(lines):
    for j, space in enumerate(line):
        if space == '@':
            rolls.add( (i,j) )

def check_perimeter(rolls, x, y):
    dirs = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]

    num_adjacent = 0
    for dx, dy in dirs:
        nx, ny = x + dx, y + dy
        if (nx, ny) in rolls:
            num_adjacent += 1
    return num_adjacent < 4

num_removed = 0
while True:
    to_remove = set()
    for x, y in rolls:
        if check_perimeter(rolls, x, y):
            to_remove.add( (x, y) )
            num_removed += 1
    if not to_remove:
        break
    rolls = rolls - to_remove

print("Number of removed rolls:", num_removed)

# for x, y in rolls:
#     if check_perimeter(rolls, x, y):
#         accessible_roles += 1

# print("Number of accessible rolls:", accessible_roles)     