import math
day = '08'
is_sample = False

if is_sample:
    with open("2025/day{}/sample_input.txt".format(day), "r") as file:
        lines = file.readlines()
else:
    with open("2025/day{}/input.txt".format(day), "r") as file:
        lines = file.readlines()

# NUM_EDGES_TO_ADD = 1000

coords = [(int(x.split(',')[0]), int(x.split(',')[1]), int(x.split(',')[2])) for x in lines]

def dist(n1, n2):
    return math.sqrt( (n1[0] - n2[0])**2 + (n1[1] - n2[1])**2 + (n1[2] - n2[2])**2 )

shortest_edges = {}
shortest_lengths = []

for i, x in enumerate(coords[0:-1]):
    for j, y in enumerate(coords[i+1:]):
        d = dist(x,y)
        shortest_edges[d] = ( x, y )
        shortest_lengths.append(d)

shortest_lengths.sort()
edges = []

for l in shortest_lengths:
    n1, n2 = shortest_edges[l]
    edges.append( (n1, n2) )
# edges is a sorted list of edges from shortest to longest

all_graphs = []

# graph is a set of connected nodes
# edges is our list of edges not in a graph
# while edges:
#     n1, n2 = edges[0]
#     edges = edges[1:]
#     graph = {n1, n2}
#     has_added = True
#     # build connected graph
#     while has_added:
#         new_edges = []
#         has_added = False
#         for n1, n2 in edges:
#             if n1 in graph or n2 in graph:
#                 graph = graph | {n1, n2}
#                 has_added = True
#             else:
#                 new_edges.append( (n1, n2) )
#         edges = new_edges.copy()
#     all_graphs.append(graph.copy())

#print('All graph: ', all_graphs)
# prod = 1
# sizes = [len(g) for g in all_graphs]
# sizes.sort(reverse=True)

# print(sizes[0] * sizes[1]* sizes[2])

def add_edge(graph_list, e):
    n1, n2 = e
    new_graph_list = []
    has_been_added = False
    added_ix = None
    for g in graph_list:
        if n1 in g or n2 in g:
            if has_been_added:
                new_graph_list[added_ix] = g | new_graph_list[added_ix]
            else:
                new_g = g | {n1, n2}
                new_graph_list.append(new_g)
                added_ix = len(new_graph_list) - 1
                has_been_added = True
        else:
            new_graph_list.append(g)
    if not has_been_added:
        new_graph_list.append( { n1, n2 })
    return new_graph_list

x,y = edges[0]
all_graphs = [{x,y}]
edges = edges[1:]

while len(all_graphs[0]) < 1000:
    new_edge = edges[0]
    all_graphs = add_edge(all_graphs, new_edge)
    edges = edges[1:]

print(new_edge)