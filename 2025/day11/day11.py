day = '11'
is_sample = False

if is_sample:
    with open("2025/day{}/sample_input.txt".format(day), "r") as file:
        lines = file.readlines()
else:
    with open("2025/day{}/input.txt".format(day), "r") as file:
        lines = file.readlines()

paths = {}

for line in lines:
    node = line.split(':')[0].strip()
    ends = [ x.strip() for x in line.split(':')[1].strip().split()]
    paths[node] = ends


start_node = 'you'
visited_nodes = set()
target_node = 'out'

def get_paths_to_target(current_node, target_node, visited, scores):
    if current_node == target_node:
        return 1

    if current_node in visited or current_node == 'out':
        return 0

    if current_node in scores:
        return scores[current_node]
    
    visited.add(current_node)
    
    total = sum(get_paths_to_target(next_node, target_node, visited.copy(), scores) for next_node in paths[current_node])
    visited.remove(current_node)
    scores[current_node] = total
    return total

def build_path_counts(start_node, end_node=None):
    curr_node = start_node
    path_counts = {start_node: 1, end_node: 0}
    node_queue = [start_node]
    visited = set([start_node])

    while node_queue:
        curr_node = node_queue.pop(0)
        for node in paths[curr_node]:
            if node in path_counts:
                path_counts[node] += path_counts[curr_node]
            else:
                path_counts[node] = path_counts[curr_node]
            if node not in visited and node != end_node and node != 'out':
                visited.add(node)
                node_queue.append(node)

    return path_counts

# svr_cts = build_path_counts('svr')[]
svr_fft = build_path_counts('svr', 'fft')['fft']
svr_dac = build_path_counts('svr', 'dac')['dac']

print("svr to fft:", svr_fft)
print("svr to dac:", svr_dac)

dac_fft = build_path_counts('dac', 'fft')['fft']
fft_dac = build_path_counts('fft', 'dac')['dac']

print("dac to fft:", dac_fft)
print("fft to dac:", fft_dac)

fft_out = build_path_counts('fft', 'out')['out']
dac_out = build_path_counts('dac', 'out')['out']

print("fft to out:", fft_out)
print("dac to out:", dac_out)

total_paths = (svr_fft * fft_dac * dac_out) + (svr_dac * dac_fft * fft_out)
print("Total paths from svr to out:", total_paths)

print("----- Using New Method -----")

svr_fft = get_paths_to_target('svr', 'fft', set(), {})
svr_dac = get_paths_to_target('svr', 'dac', set(), {})

fft_dac = get_paths_to_target('fft', 'dac', set(), {})
dac_fft = get_paths_to_target('dac', 'fft', set(), {})

fft_out = get_paths_to_target('fft', 'out', set(), {})
dac_out = get_paths_to_target('dac', 'out', set(), {})

print("svr to fft:", svr_fft)
print("svr to dac:", svr_dac)

print("dac to fft:", dac_fft)
print("fft to dac:", fft_dac)

print("fft to out:", fft_out)
print("dac to out:", dac_out)

total_paths = (svr_fft * fft_dac * dac_out) + (svr_dac * dac_fft * fft_out)
print("Total paths from svr to out:", total_paths)