from pathlib import Path
import math


day = '06'
is_sample = False

input_name = "sample_input.txt" if is_sample else "input.txt"
with Path(__file__).with_name(input_name).open(encoding="utf-8") as file:
    lines = file.readlines()

edges = {}
for line in lines:
    a, b_set = line.strip().split('-')
    b_set = set(b_set.split(','))
    edges[a] = b_set

edge_copy = edges.copy()
for a, b_set in edge_copy.items():
    for b in b_set:
        edges.setdefault(b, set()).add(a)

# Find a corner
def find_corner(edges):
    for a, b_set in edges.items():
        if len(b_set) == 2:
            return a
    return None

max_node = len(edges)

# Part 1
# center = int(math.sqrt(max_node) / 2)
# print(f"Max node: {max_node}, Center: {center}")

# next_diag = find_corner(edges)

# visited = set()
# visited.add(next_diag)

# distance = 0
# while distance < center:
#     cur_diag = next_diag
#     next_edges = edges[cur_diag] - visited
#     next_edge_a = next_edges.pop()
#     next_edge_b = next_edges.pop()
#     visited.add(next_edge_a)
#     visited.add(next_edge_b)

#     next_diag, = (edges[next_edge_a] & edges[next_edge_b]) - {cur_diag}
#     print(f"Corner: {cur_diag}, Next edges: {next_edge_a, next_edge_b}, Next diag: {next_diag}, Visited: {visited}")

#     distance += 1

# print(f"Day {day} Part 1: {next_diag}")

# part 2
edges

one_coords = (-1,-1)
two_coords = (-1,-1)
three_coords = (-1,-1)
year_coords = (-1,-1)

corner = find_corner(edges)

# top row
grid = []
cur_row = [corner]
for i in range(40):
    next_edges = list(edges[cur_row[i]])
    next_node = ''

    for e in next_edges:
        if e != cur_row[i-1] and len(edges[e]) < 4:
            next_node = e
            break
    edges[cur_row[i]].discard(e)
    edges[e].discard(cur_row[i])
    cur_row.append(next_node)

grid.append(cur_row.copy())

# remaining rows
for j in range(40):
    next_corner = edges[cur_row[0]].pop()
    edges[next_corner].discard(cur_row[0])

    cur_row = []
    cur_row.append(next_corner)
        
    for i in range(40):
        next_nodes = edges[cur_row[i]] & edges[grid[j][i+1]]
        next_node = next_nodes.pop()
        if next_node in ['1','2','3','2026']:
            print(f"Node {next_node} has coords {j},{i}")
        edges[cur_row[i]].discard(next_node)
        edges[next_node].discard(cur_row[i])
        cur_row.append(next_node)

    grid.append(cur_row.copy())

# I got my answers using paper after this :D 