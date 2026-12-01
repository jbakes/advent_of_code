day = '12'
is_sample = False

if is_sample:
    with open("2025/day{}/sample_input.txt".format(day), "r") as file:
        data = file.read()
else:
    with open("2025/day{}/input.txt".format(day), "r") as file:
        data = file.read()

# parse
data = data.split('\n\n')
shapes = {}

for shape in data[:-1]:
    ix = int(shape.split(':')[0].strip())
    shape_data = [line.strip() for line in shape.split('\n')[1:]]
    shape_coords = set()
    for i, row in enumerate(shape_data):
        shape_coords = shape_coords.union( set([(i, j) for j, c in enumerate(row) if c == '#']))
    shapes[ix] = shape_coords

# print(shapes)

grids = []
for grid in data[-1].splitlines():
    size_x, size_y = map(int, grid.split(':')[0].split('x'))
    shape_counts = [int(x) for x in grid.split(':')[1].strip().split()]
    grids.append((size_x, size_y, shape_counts))

# print(grids)

def rot90(coords):
    rotated = set()
    for r, c in coords:
        x, y = c - 1, r - 1        # shift so center is (0,0)
        x, y = -y, x               # rotate 90° clockwise
        rotated.append((y + 1, x + 1))
    return rotated

def flip_horiz(coords):
    flipped = []
    for r, c in coords:
        flipped.append((r, 2 - c))  # 2 is last column index
    return flipped

def flip_vert(coords):
    flipped = []
    for r, c in coords:
        flipped.append((2 - r, c))  # 2 is last row index
    return flipped

def is_grid_big_enough(grid):
    size_x, size_y, shape_counts = grid
    total_shape_area = 0
    for ix, count in enumerate(shape_counts):
        shape_area = len(shapes[ix])
        total_shape_area += shape_area * count
    return total_shape_area <= size_x * size_y

for grid in grids:
    if not is_grid_big_enough(grid):
        continue
    