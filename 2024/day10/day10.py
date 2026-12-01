day = '10'
is_sample = False

if is_sample:
    with open("2024/day{}/sample_input.txt".format(day), "r") as file:
        lines = file.readlines()
else:
    with open("2024/day{}/input.txt".format(day), "r") as file:
        lines = file.readlines()

topo_map = [[int(i) for i in line.strip()] for line in lines]

trailheads = []
# peaks = set()
peaks = []
for i in range(len(topo_map)):
    for j in range(len(topo_map[0])):
        if topo_map[i][j] == 0:
            trailheads.append( (i,j) )
        if topo_map[i][j] == 9:
            # peaks.add( (i,j) )
            peaks.append( (i,j) )

print(f"Trailheads: {trailheads}")
print(f"Peaks: {peaks}")

def get_peaks(loc, topo_map):
    i, j = loc
    height = topo_map[i][j]
    # print(f"At location {loc} with height {height}")

    if height == 9: # Reached peak
        # s = set()
        # s.add(loc)
        return [loc]
    
    valid_steps = set()
    if i > 0:
        if topo_map[i-1][j] == height + 1:
            valid_steps.add( (i-1, j) )
    if i < len(topo_map) - 1:
        if topo_map[i+1][j] == height + 1:
            valid_steps.add( (i+1, j) )
    if j > 0:
        if topo_map[i][j-1] == height + 1:
            valid_steps.add( (i, j-1) )
    if j < len(topo_map[0]) - 1:
        if topo_map[i][j+1] == height + 1:
            valid_steps.add( (i, j+1) )

    solutions = []
    while valid_steps:
        v = valid_steps.pop()
        result = get_peaks(v, topo_map)
        if result is not None:
            solutions += result
    
    return solutions

sum = 0
for trailhead in trailheads:
    result = get_peaks(trailhead, topo_map)
    if result is not None:
        sum += len(result)

print(f"Part 1 answer: {sum}")
