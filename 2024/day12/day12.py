day = '12'
is_sample = False

if is_sample:
    with open("2024/day{}/sample_input.txt".format(day), "r") as file:
        lines = file.readlines()
else:
    with open("2024/day{}/input.txt".format(day), "r") as file:
        lines = file.readlines()

garden = [list(line.strip()) for line in lines]
plant_dict = {}

def build_zone(garden, ix, iy, visited):
    stack = [(ix, iy)]
    plant = garden[ix][iy]
    zone = []

    while stack:
        x, y = stack.pop()
        if (x, y) in visited:
            continue
        visited.add((x, y))
        zone.append((x, y))

        # Check neighbors (up, down, left, right)
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            if 0 <= nx < len(garden) and 0 <= ny < len(garden[0]):
                if garden[nx][ny] == plant and (nx, ny) not in visited:
                    stack.append((nx, ny))
    
    return zone

def get_perimeter_contribution(garden, ix, iy):
    plant = garden[ix][iy]
    perimeter = 0
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]  # Up, Down, Left, Right
    for dx, dy in directions:
        nx, ny = ix + dx, iy + dy
        if nx < 0 or nx >= len(garden) or ny < 0 or ny >= len(garden[0]):
            perimeter += 1  # Edge of the garden
        elif garden[nx][ny] != plant:
            perimeter += 1  # Adjacent to different plant or empty
    return perimeter

def count_sides(garden, zone):
    edges = {(1, 0): [], (0, 1): [], (-1, 0): [], (0, -1): []}
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]  # Up, Down, Left, Right

    for plant_x, plant_y in zone:
        for dx, dy in directions:
            nx, ny = plant_x + dx, plant_y + dy
            if nx < 0 or nx >= len(garden) or ny < 0 or ny >= len(garden[0]) or garden[nx][ny] != garden[plant_x][plant_y]:
                if (dx, dy) == (-1, 0): # top edge 
                    edges[(dx, dy)].append((plant_x, plant_y))
                elif (dx, dy) == (1, 0): # bottom edge
                    edges[((dx, dy))].append((plant_x + 1, plant_y))
                elif (dx, dy) == (0, -1): # left edge
                    edges[(dx, dy)].append((plant_x, plant_y))
                elif (dx, dy) == (0, 1): # right edge   
                    edges[(dx, dy)].append((plant_x, plant_y + 1))

    num_sides = 0
    for dir in directions:
        if dir in [(-1, 0), (1, 0)]:  # vertical edges
            same_coord = 0
            dif_coord = 1
        else:  # horizontal edges
            same_coord = 1
            dif_coord = 0

        dir_edges = edges[dir]
        dir_edges = sorted(dir_edges, key=lambda x: (x[same_coord], x[dif_coord]))
        
        num_sides += 1  # First edge always adds a side
        for ix in range(len(dir_edges) - 1):
            if dir_edges[ix][same_coord] == dir_edges[ix+1][same_coord] and dir_edges[ix][dif_coord] + 1 == dir_edges[ix+1][dif_coord]:
                continue
            num_sides += 1
    return num_sides

visited_plants = set()
total_price = 0

for ix, row in enumerate(garden):
    for iy, plant in enumerate(row):
        if (ix, iy) in visited_plants:
            continue
        zone = build_zone(garden, ix, iy, visited_plants)
        visited_plants.update(zone)

        area = len(zone)
        # perimeter = sum(get_perimeter_contribution(garden, x, y) for x, y in zone)
        perimeter = count_sides(garden, zone)
        # print(f"Plant at ({ix},{iy}) of type '{plant}' has area {area} and perimeter {perimeter}")
        total_price += area * perimeter

print(f"Total price of the garden: {total_price}")
# print(plant_dict)