day = '06'
is_sample = False

if is_sample:
    with open("2025/day{}/sample_input.txt".format(day), "r") as file:
        lines = file.readlines()
else:
    with open("2025/day{}/input.txt".format(day), "r") as file:
        lines = file.readlines()

# values = []
# for line in lines:
#     values.append(line.strip().split())

# eqns = [list(row) for row in zip(*values)]

# sum_eqns = 0
# for e in eqns:
#     sum_eqns += eval( e[-1].join(e[0:-1]))

# print("Sum of equations:", sum_eqns)

values = [list(line) for line in lines]
ops = [x for x in values[-1] if x != ' ']
values = values[0:-1]
values = [list(row) for row in zip(*values)]

eqns = []
nums = []
for value in values:
    num = ''.join(value).strip()
    if num == '':
        eqns.append(nums)
        nums = []
    else:
        nums.append(int(num))

sum_eqns = 0
for i in range(len(eqns)):
    sum_eqns += eval( ops[i].join([str(j) for j in eqns[i]]))

print(sum_eqns)