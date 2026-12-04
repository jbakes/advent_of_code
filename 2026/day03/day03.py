from pathlib import Path


day = '03'
is_sample = False

input_name = "sample_input.txt" if is_sample else "input.txt"
with Path(__file__).with_name(input_name).open(encoding="utf-8") as file:
    lines = file.readlines()

# get coordinates of trees
trees_by_row = {}
for x, line in enumerate(lines):
    for y, char in enumerate(line.strip()):
        if char == '#':
            if x not in trees_by_row:
                trees_by_row[x] = []
            trees_by_row[x].append(y)

def check_in_trees( coords ):
    x, y = coords
    return x in trees_by_row and y in trees_by_row[x]

num_reg_squares = 0
for x in trees_by_row.keys():
    for i, y in enumerate(trees_by_row[x]):
        top_left = (x, y)
        remaining_trees_in_row = trees_by_row[x][i + 1:]
        for y2 in remaining_trees_in_row:
            top_right = (x, y2) 
            # check if there are trees in the rows below
            bottom_left = (x + y2 - y, y) 
            bottom_right = (x + y2 - y, y2) 

            if check_in_trees(bottom_left) and check_in_trees(bottom_right):
                num_reg_squares += 1

print(f"Day {day} Part 1: {num_reg_squares}")


# Part 2: diagnoal squares
def get_trees_down_right(x,y):
    trees = []
    rows = [key for key in trees_by_row.keys() if key >= x]
    for r in rows:
        for c in trees_by_row[r]:
            if c > y:
                trees.append((r,c))
    return trees

num_weird_squares = 0
for x in trees_by_row.keys():
    for i, y in enumerate(trees_by_row[x]):
        top = (x, y)
        right_trees = get_trees_down_right(x, y)
        for r, c in right_trees:
            right = (r, c)
            right_distance = c - y
            down_distance = r - x
            bottom = (r + right_distance, c - down_distance)
            left = (x + right_distance, y - down_distance)

            if check_in_trees(bottom) and check_in_trees(left):
                num_weird_squares += 1

print(f"Day {day} Part 2: {num_weird_squares}")