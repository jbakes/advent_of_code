import re
from collections import deque
import sympy as sp
from itertools import product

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

def solve_integer_min_sum(coeff_matrix, rhs_vector, nonneg=True, search_range=(-50, 50)):
    """
    coeff_matrix: list of rows, each row is a list/tuple of length n
    rhs_vector:   list of RHS constants, same length as coeff_matrix
    nonneg:       if True, require all c[i] >= 0
    search_range: (min, max) for each free parameter when brute-forcing

    Returns: (param_assignment_dict, [c0..c{n-1}], min_sum)
    """

    m = len(coeff_matrix)
    n = len(coeff_matrix[0])

    # Create variables c0, c1, ..., c{n-1}
    c = sp.symbols(f'c0:{n}', integer=True)

    # Build equations: sum_j A[i][j] * c[j] = rhs[i]
    eqs = []
    for row, rhs in zip(coeff_matrix, rhs_vector):
        eqs.append(sp.Eq(sum(ci * v for ci, v in zip(c, row)), rhs))

    # Solve symbolically
    sol_set = sp.linsolve(eqs, c)
    sol_vec = list(sol_set)[0]

    print("Symbolic solution:", sol_vec)
    params = list(sol_vec.free_symbols)
    print("Free params:", params)

    if len(params) > 2:
        print("Too many free parameters; aborting search.")
        return None, None, None

    # Helper: check if value is an integer (after substituting parameters)
    def is_integer_value(v):
        v_simpl = sp.simplify(v)
        num, den = sp.fraction(v_simpl)
        # den == 1 ⇒ it's an integer
        return den == 1

    # No free parameters → unique candidate solution
    if len(params) == 0:
        vals = [sp.simplify(v) for v in sol_vec]
        if not all(is_integer_value(v) for v in vals):
            return None, None, None
        vals_int = [int(v) for v in vals]
        if nonneg and any(v < 0 for v in vals_int):
            return None, None, None
        S = sum(vals_int)
        return {}, vals_int, S

    # With free parameters → brute force over a box
    best_sum = None
    best_param_vals = None
    best_solution = None

    param_ranges = [range(search_range[0], search_range[1] + 1) for _ in params]

    for param_values in product(*param_ranges):
        subs = dict(zip(params, param_values))
        vals = [expr.subs(subs) for expr in sol_vec]

        # All c[i] must be integers
        if not all(is_integer_value(v) for v in vals):
            continue

        vals_int = [int(sp.simplify(v)) for v in vals]

        # Non-negativity constraint (optional)
        if nonneg and any(v < 0 for v in vals_int):
            continue

        S_val = sum(vals_int)
        if best_sum is None or S_val < best_sum:
            best_sum = S_val
            best_param_vals = subs
            best_solution = vals_int

    return best_param_vals, best_solution, best_sum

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
    print("Program ", i)
    i += 1
    rhs_vector = list(program['joltages'])
    coeff_matrix = build_coeff_matrix(program['buttons'])
    param_vals, solution, sum_val = solve_integer_min_sum(coeff_matrix, rhs_vector)
    print("  Total presses:", sum_val)
    if not sum_val is None:
        total_pushes += sum_val
    # print("Best params:", param_vals)
    # print("Best solution:", solution)
    # print("Min sum:", sum_val)

print("Total pushes:", total_pushes)
# 18713