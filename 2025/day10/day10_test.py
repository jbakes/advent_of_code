import re
from collections import deque
import pulp

day = '10'
is_sample = False

if is_sample:
    with open("2025/day{}/sample_input.txt".format(day), "r") as file:
        lines = file.readlines()
else:
    with open("2025/day{}/input.txt".format(day), "r") as file:
        lines = file.readlines()

# line comes in like:
# [.##.] (3) (1,3) (2) (2,3) (0,2) (0,1) {3,5,4,7}
# Machines: [.##.]
# Buttons: (3) (1,3) (2) (2,3) (0,2) (0,1)
# Joltages: {3,5,4,7}

programs = []
for line in lines:
    machine_part = re.search(r'\[([.#]+)\]', line).group(1)
    button_parts = re.findall(r'\(([^)]+)\)', line)
    joltage_part = re.search(r'\{([\d,]+)\}', line).group(1)

    machine = tuple(c == '#' for c in machine_part)
    buttons = [tuple(int(num.strip()) for num in part.split(',')) for part in button_parts]
    joltages = tuple(int(x) for x in joltage_part.split(','))

    program = {
        'machine': machine,
        'buttons': buttons,
        'joltages': joltages
    }
    programs.append(program)

def press_button(machine, button):
    new_machine = list(machine)
    for i in button:
        new_machine[i] = not new_machine[i]
    return tuple(new_machine)

def press_joltage_button(joltages, button):
    new_joltages = list(joltages)
    for i in button:
        new_joltages[i] = new_joltages[i] + 1
    return tuple(new_joltages)

def is_overloaded(goal_node, current_node):
    for g, c in zip(goal_node, current_node):
        if c > g:
            return True
    return False

def bfs(buttons, goal_node):
    start_node = tuple(False for _ in goal_node)
    depth = 0
    visited = set()  # To keep track of visited nodes
    queue = deque([(start_node, depth)])  # Initialize a queue with the starting node
    visited.add(start_node)

    while queue:
        current_node, depth = queue.popleft()  # Dequeue the first node

        # Enqueue all unvisited neighbors
        for button in buttons:
            next_node = press_button(current_node, button)
            if next_node == goal_node:
                return depth + 1
            if next_node not in visited:
                visited.add(next_node)
                queue.append((next_node, depth + 1))

    return -1

# machine = programs[0]['machine']
# buttons = programs[0]['buttons']
# joltages = programs[0]['joltages']

# total_steps = 0
# for i, program in enumerate(programs):
#     machine = program['machine']
#     buttons = program['buttons']
#     joltages = program['joltages']

#     total_steps += bfs(buttons, machine)

# print("Total steps:", total_steps)


# Part 2:
def solve_integer_min_sum(coeff_matrix, rhs_vector, nonneg=True, search_range=None):
    """
    Solve coeff_matrix * c = rhs_vector for integer c[0..n-1],
    optionally requiring c[i] >= 0, and minimize sum(c).

    This version uses PuLP (MILP solver) only.

    Args:
        coeff_matrix: list of rows, each row is a list/tuple of length n
        rhs_vector:   list of RHS constants, same length as coeff_matrix
        nonneg:       if True, constrain c[i] >= 0
        search_range: ignored (kept only for backward compatibility)

    Returns:
        (param_vals, solution, total_sum)
        where:
          - param_vals is an empty dict (no symbolic params in ILP mode)
          - solution is a list [c0, c1, ..., c_{n-1}] of ints
          - total_sum is sum(solution)
        or (None, None, None) if no feasible integer solution exists.
    """
    m = len(coeff_matrix)
    if m == 0:
        return {}, [], 0

    n = len(coeff_matrix[0])
    if any(len(row) != n for row in coeff_matrix):
        raise ValueError("All rows in coeff_matrix must have the same length")

    if len(rhs_vector) != m:
        raise ValueError("rhs_vector length must match number of rows in coeff_matrix")

    # Create MILP problem: minimize sum(c_i)
    prob = pulp.LpProblem("min_sum_c", pulp.LpMinimize)

    # Decision variables c0..c{n-1}
    if nonneg:
        c_vars = [pulp.LpVariable(f"c{i}", lowBound=0, cat="Integer") for i in range(n)]
    else:
        c_vars = [pulp.LpVariable(f"c{i}", cat="Integer") for i in range(n)]

    # Objective: minimize sum(c_i)
    prob += pulp.lpSum(c_vars), "TotalSum"

    # Constraints: A * c = b
    for row, rhs in zip(coeff_matrix, rhs_vector):
        prob += (pulp.lpSum(a * v for a, v in zip(row, c_vars)) == rhs)

    # Solve using CBC (default PuLP solver)
    prob.solve(pulp.PULP_CBC_CMD(msg=False))

    status = pulp.LpStatus[prob.status]
    if status != "Optimal":
        # No feasible optimal integer solution
        return None, None, None

    solution = [int(pulp.value(v)) for v in c_vars]
    total_sum = sum(solution)

    # Keep API compatible: return empty dict for "params"
    return {}, solution, total_sum

def build_coeff_matrix(buttons):
    max_index = max(max(b) for b in buttons)
    matrix = []
    for button in buttons:
        matrix.append([1 if i in button else 0 for i in range(max_index + 1)])
       
    transposed_matrix = list(row for row in zip(*matrix))
    return transposed_matrix

total_pushes = 0
i = 0
for program in programs:
    # if i in {155, 195}:
    print("Program ", i)
    rhs_vector = list(program['joltages'])
    coeff_matrix = build_coeff_matrix(program['buttons'])
    # print("Coeff matrix:", coeff_matrix)
    # print("RHS vector:", rhs_vector)
    param_vals, solution, sum_val = solve_integer_min_sum(coeff_matrix, rhs_vector)
    print("  Total presses:", sum_val)
    if not sum_val is None:
        total_pushes += sum_val
    # print("Best params:", param_vals)
    # print("Best solution:", solution)
    # print("Min sum:", sum_val)
    i += 1

print("Total pushes:", total_pushes)
# 18713
