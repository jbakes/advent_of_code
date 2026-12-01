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
def solve_integer_min_sum(coeff_matrix, rhs_vector, nonneg=True, search_range=(-50, 200)):
    """
    Solve coeff_matrix * c = rhs_vector for integer c[0..n-1],
    optionally requiring c[i] >= 0, and minimize sum(c).

    coeff_matrix: list of rows, each row is a list/tuple of length n
    rhs_vector:   list of RHS constants, same length as coeff_matrix
    nonneg:       if True, require all c[i] >= 0
    search_range: (min, max) for each free parameter before tightening

    Returns: (param_assignment_dict, [c0..c{n-1}], min_sum)
             or (None, None, None) if no solution in the search box.
    """

    # Build A*c = b
    A = sp.Matrix(coeff_matrix)
    b = sp.Matrix(rhs_vector)

    # Solve symbolically using Gauss-Jordan; this gives us true parameter symbols tau0, tau1, ...
    sol_vec, param_vec = A.gauss_jordan_solve(b)
    sol_vec = [sp.simplify(e) for e in sol_vec]
    param_syms = list(param_vec)  # e.g. [tau0, tau1, tau2]

    # Helper: is this a concrete integer (no symbols, denominator 1)?
    def is_integer_value(v):
        v_simpl = sp.simplify(v)
        if v_simpl.free_symbols:
            return False
        num, den = sp.fraction(v_simpl)
        return den == 1

    # No free parameters → unique candidate solution
    if len(param_syms) == 0:
        vals = [sp.simplify(v) for v in sol_vec]
        if not all(is_integer_value(v) for v in vals):
            return None, None, None
        vals_int = [int(sp.simplify(v)) for v in vals]
        if nonneg and any(v < 0 for v in vals_int):
            return None, None, None
        S = sum(vals_int)
        return {}, vals_int, S

    # Start with a base range for each parameter
    base_lo, base_hi = search_range
    param_bounds = {p: [base_lo, base_hi] for p in param_syms}

    # Auto-tighten parameter ranges using 1-parameter nonneg constraints: c_i(expr) >= 0
    if nonneg:
        for expr in sol_vec:
            for p in param_syms:
                syms = expr.free_symbols

                # If expr doesn't depend on this param at all
                if p not in syms:
                    # If it has no params at all and is always negative, infeasible
                    if not syms and expr < 0:
                        return None, None, None
                    continue

                # If expr depends on other params too, skip it for this p
                if syms - {p}:
                    continue

                # Now expr is affine in p only: expr = a*p + b
                a = sp.simplify(sp.diff(expr, p))
                b0 = sp.simplify(expr.subs({p: 0}))

                if a == 0:
                    # Actually constant in p; if it's negative, infeasible
                    if b0 < 0:
                        return None, None, None
                    continue

                # Inequality: a*p + b0 >= 0
                bound = -b0 / a
                if a > 0:
                    lo = int(sp.ceiling(bound))
                    param_bounds[p][0] = max(param_bounds[p][0], lo)
                else:  # a < 0
                    hi = int(sp.floor(bound))
                    param_bounds[p][1] = min(param_bounds[p][1], hi)

    # Build final integer ranges for brute-force search
    param_ranges = []
    for p in param_syms:
        lo, hi = param_bounds[p]
        lo = max(lo, base_lo)
        hi = min(hi, base_hi)
        if lo > hi:
            return None, None, None
        param_ranges.append(range(lo, hi + 1))

    # Brute-force over the tightened parameter box to find min-sum nonnegative integer solution
    best_sum = None
    best_param_vals = None
    best_solution = None

    for param_values in product(*param_ranges):
        subs = dict(zip(param_syms, param_values))
        vals = [expr.subs(subs) for expr in sol_vec]

        # All c[i] must be concrete integers
        if not all(is_integer_value(v) for v in vals):
            continue

        vals_int = [int(sp.simplify(v)) for v in vals]

        # Enforce non-negativity if requested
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
    # if i in {195}:
    print("Program ", i)
    rhs_vector = list(program['joltages'])
    coeff_matrix = build_coeff_matrix(program['buttons'])
    print("Coeff matrix:", coeff_matrix)
    print("RHS vector:", rhs_vector)
    param_vals, solution, sum_val = solve_integer_min_sum(coeff_matrix, rhs_vector)
    print("  Total presses:", sum_val)
    if not sum_val is None:
        total_pushes += sum_val
    # print("Best params:", param_vals)
    # print("Best solution:", solution)
    # print("Min sum:", sum_val)
    i += 1

print("Total pushes:", total_pushes)
# 18713 + 728 + 172+ 173
