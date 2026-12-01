day = '13'
is_sample = False

if is_sample:
    with open("2024/day{}/sample_input.txt".format(day), "r") as file:
        lines = file.readlines()
else:
    with open("2024/day{}/input.txt".format(day), "r") as file:
        lines = file.readlines()

# Parse this input
# Button A: X+94, Y+34
# Button B: X+22, Y+67
# Prize: X=8400, Y=5400

data = [line.strip() for line in lines]

instructions = []
curr_instruction = {}

for instruction in data:
    parts = instruction.split(':')
    label = parts[0].strip()

    if label.startswith("Button"):
        coords_part = parts[1].strip().split(',')
        x = int(coords_part[0].replace('X+', '').strip())
        y = int(coords_part[1].replace('Y+', '').strip())
        curr_instruction[label[-1]] = (x, y)
    elif label == "Prize":
        coords_part = parts[1].strip().split(',')
        x = int(coords_part[0].replace('X=', '').strip()) + 10_000_000_000_000
        y = int(coords_part[1].replace('Y=', '').strip()) + 10_000_000_000_000
        curr_instruction['Prize'] = (x, y)
        instructions.append(curr_instruction)
        curr_instruction = {}

# Sample output of parsed instructions
# {'A': (94, 34), 'B': (22, 67), 'Prize': (8400, 5400)}
def cost(num_A, num_B):
    return num_A * 3 + num_B

def solve_instruction(instruction):
    button_a = instruction['A']
    button_b = instruction['B']
    prize = instruction['Prize']

    curr_a = -1
    curr_b = 101
 
    best_cost = 500
    best_a = 0
    best_b = 101

    num_solutions = 0

    while True:
        pos_x = curr_a * button_a[0] + curr_b * button_b[0]
        pos_y = curr_a * button_a[1] + curr_b * button_b[1]

        if pos_x == prize[0] and pos_y == prize[1]:
            num_solutions += 1
            if best_cost >= cost(curr_a, curr_b):
                best_cost = cost(curr_a, curr_b)
                best_a = curr_a
                best_b = curr_b
            curr_b -= 1

        elif pos_x > prize[0] or pos_y > prize[1]:
            if curr_b == 0:
                break
            curr_b -= 1
        else:
            curr_a += 1

    if best_cost == 500:
        return None, None, 0, 0
    return best_a, best_b, best_cost, num_solutions

tot_cost = 0
for instruction in instructions:
    a, b, c, n = solve_instruction(instruction)
    print(f"Instruction: {instruction}, Button A presses: {a}, Button B presses: {b}, Cost: {c}, Number of solutions: {n}")
    tot_cost += c

print(f"Total cost for all instructions: {tot_cost}")
