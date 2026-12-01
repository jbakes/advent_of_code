from itertools import product

day = '07'
is_sample = True

if is_sample:
    with open("2024/day{}/sample_input.txt".format(day), "r") as file:
        lines = file.readlines()
else:
    with open("2024/day{}/input.txt".format(day), "r") as file:
        lines = file.readlines()

# Lines looks like this:
# 3267: 81 40 27
values = []
operators = []
for line in lines:
    parts = line.split(":")
    values.append(int(parts[0].strip()))
    operators.append( [int(x) for x in parts[1].strip().split(" ")] )

def test_ops(v, ops):
    n = len(ops) - 1
    op_strings = []

    # Generate all combinations of '*', '+', ' '
    for ops_combo in product(['*', '+'], repeat=n):
        op_strings.append(''.join(ops_combo))

    for op_string in op_strings:
        test_value = ops[0]
        for i in range(len(ops) - 1):
            test_value = eval(f"{test_value} {op_string[i]} {ops[i+1]}".replace(' ', ''))
        if test_value == v:
            print(f"Found match for {v} with ops {ops}: {op_string}")
            return True

    for ops_combo in product(['*', '+', ' '], repeat=n):
        op_string = ''.join(ops_combo)
        test_value = ops[0]
        
        for i in range(len(ops) - 1):
            test_value = eval(f"{test_value} {op_string[i]} {ops[i+1]}".replace(' ', ''))
        if test_value == v:
            print(f"Found match for {v} with ops {ops}: `{op_string}`")
            return True

    return False

successes = 0
for i in range(len(values)):
    v = values[i]
    ops = operators[i]
    if test_ops(v, ops):
        successes += v

print(f"Total of successes: {successes}")