import re
from pathlib import Path

day = '05'
is_sample = False

input_name = "sample_input.txt" if is_sample else "input.txt"
with Path(__file__).with_name(input_name).open(encoding="utf-8") as file:
    lines = file.readlines()


def apply_a(value, d):
    # print(f"apply_a({value}, {d})")
    return int(str(value) + str(d))

def apply_mult_a(value, d):
    # print(f"apply_mult_a({value}, {d})")
    return value * d

def apply_div_a(value, d):
    # print(f"apply_div_a({value}, {d})")
    return value // d

def apply_repl_a_b(value, a, b):
    # print(f"apply_repl_a_b({value}, {a}, {b})")
    return int(str(value).replace(str(a), str(b)))

def apply_oct(value):
    # print(f"apply_oct({value})")
    return int(str(oct(value))[2:])

def apply_bkspc(value):
    # print(f"apply_bkspc({value})")
    return value // 10

def parse_button(button):
    if button == 'bksp':
        return apply_bkspc
    if button == 'oct':
        return apply_oct
    if '->' in button:
        a, b = map(int, button.split('->'))
        return lambda value: apply_repl_a_b(value, a, b)
    if button.startswith('*'):
        digit = int(button[1:])
        return lambda value: apply_mult_a(value, digit)
    if button.startswith('/'):
        digit = int(button[1:])
        return lambda value: apply_div_a(value, digit)
    digit = int(button)
    return lambda value: apply_a(value, digit)


if is_sample:
    fns = [
        lambda value: apply_mult_a(value, 1), # 0
        lambda value: apply_a(value, 9), # 1
        lambda value: apply_mult_a(value, 9), # 2
        lambda value: apply_div_a(value, 2), # 3
        lambda value: apply_repl_a_b(value, 1, 9), # 4
        lambda value: apply_oct(value), # 5
        lambda value: apply_bkspc(value) # 6
    ]
else:
    buttons = re.findall(r'\[([^\]]+)\]', ''.join(lines))
    fns = [lambda value: value]
    fns.extend(parse_button(button.strip()) for button in buttons)


start = 0
values = set()

for i in range(len(fns)):
    for j in range(len(fns)):
        for k in range(len(fns)):
            values.add(fns[k](fns[j](fns[i](start))))

print(f"Day {day} Part 1: {sum(values)}")

# part 2

values = set()
values.add(start)

while True:
    curr_size = len(values)

    for i in range(len(fns)):
        for val in list(values):
            new_val = fns[i](val)
            if len(str(new_val)) < 5:
                values.add(new_val)

    if len(values) == curr_size:
        break

print(f"Day {day} Part 2: {sum(values)}")
