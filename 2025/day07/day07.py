day = '07'
is_sample = False

if is_sample:
    with open("2025/day{}/sample_input.txt".format(day), "r") as file:
        lines = file.readlines()
else:
    with open("2025/day{}/input.txt".format(day), "r") as file:
        lines = file.readlines()

splitters = set()
for i, line in enumerate(lines):
    for j in range(len(line)):
        if line[j] == 'S':
            start = (i,j)
        elif line[j] == '^':
            splitters.add( (i,j) )

# print('Start:', start)
# print('Splitters: ', splitters)

active_cols = {}
active_cols[start[1]] = 1 
new_active_cols = active_cols.copy()

for row in range(len(lines)):
    for col in active_cols:
        if (row, col) in splitters:
            splitters.remove( (row, col) )
            if col+1 in new_active_cols:
                new_active_cols[col+1] += active_cols[col]
            else:
                new_active_cols[col+1] = active_cols[col]
            if col-1 in new_active_cols:
                new_active_cols[col-1] += active_cols[col]
            else:
                new_active_cols[col-1] = active_cols[col]
            new_active_cols[col] = 0
    active_cols = new_active_cols.copy()

tot_timelines = sum( active_cols.values())

print('Total timelines: ', tot_timelines)