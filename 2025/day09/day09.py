day = '09'
is_sample = False

if is_sample:
    with open("2025/day{}/sample_input.txt".format(day), "r") as file:
        lines = file.readlines()
else:
    with open("2025/day{}/input.txt".format(day), "r") as file:
        lines = file.readlines()

coords = [ (int(x.split(',')[0]), int(x.split(',')[1])) for x in lines]

def get_area(x, y):
    return abs((x[0] - y[0] + 1) * (x[1] - y[1] + 1))

# max_area = 0
# for i, x in enumerate(coords):
#     for j, y in enumerate(coords[i+1:]):
#         max_area = max(get_area(x,y), max_area)

# add the green squares
green_coords = []
for i in range(len(coords)):
    ax, ay = coords[i-1]
    bx, by = coords[i]
    if ax == bx:
        for j in range(1 + min(ay, by), max(ay, by)):
            green_coords.append( (ax, j))
    else:
        for j in range(1 + min(ax, bx), max(ax, bx)):
            green_coords.append( (j, ay))

boundary = set(coords) | set(green_coords)

min_x = min(x for x, _ in coords)
max_x = max(x for x, _ in coords)
min_y = min(y for _, y in coords)
max_y = max(y for _, y in coords)

# Flood-fill from just outside the bounding box to mark all reachable "outside" cells.
from collections import deque
from bisect import bisect_left

outside = set()
queue = deque()
start = (min_x - 1, min_y - 1)
queue.append(start)
outside.add(start)

def neighbors(x, y):
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        yield x + dx, y + dy

print("Beginning flood")
while queue:
    x, y = queue.popleft()
    for nx, ny in neighbors(x, y):
        if nx < min_x - 1 or nx > max_x + 1 or ny < min_y - 1 or ny > max_y + 1:
            continue
        if (nx, ny) in boundary or (nx, ny) in outside:
            continue
        outside.add((nx, ny))
        queue.append((nx, ny))
print("Flood complete")

# Anything in the expanded box that is neither boundary nor reachable from outside is inside.
inside = {
    (x, y)
    for x in range(min_x, max_x + 1)
    for y in range(min_y, max_y + 1)
    if (x, y) not in boundary and (x, y) not in outside
}

# Pre-index outside points by x with sorted y-lists for fast range checks.
outside_by_x = {}
for x, y in outside:
    outside_by_x.setdefault(x, []).append(y)
for y_list in outside_by_x.values():
    y_list.sort()

def has_outside(out_c, a, b):
    """Return True if any outside coordinate lies in the axis-aligned rectangle a..b (inclusive)."""
    min_x = min(a[0], b[0])
    max_x = max(a[0], b[0])
    min_y = min(a[1], b[1])
    max_y = max(a[1], b[1])

    for x in range(min_x, max_x + 1):
        y_list = outside_by_x.get(x)
        if not y_list:
            continue
        idx = bisect_left(y_list, min_y)
        if idx < len(y_list) and y_list[idx] <= max_y:
            return True
    return False

print("Beginning max area checks")

check_count = 0
max_area = 0
for i, x in enumerate(coords):
    for j, y in enumerate(coords[i+1:]):
        check_count += 1
        if check_count % 25 == 0:
            print("Check: ", check_count)
        a = get_area(x,y)
        if a > max_area:
            if not has_outside(outside, x, y):
                max_area = a
                print("set max area to: ", a)

print(max_area)
