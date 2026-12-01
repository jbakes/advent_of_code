day = '01'
is_sample = False

if is_sample:
    with open("2025/day{}/sample_input.txt".format(day), "r") as file:
        lines = file.readlines()
else:
    with open("2025/day{}/input.txt".format(day), "r") as file:
        lines = file.readlines()

data = [line.strip() for line in lines]

dial = 50
new_dial = dial
zeros = 0

for spin in data:
    spin_amt = int(spin[1:])

    print("Current dial position:", dial, "spinning", spin)

    if spin[0] == 'R':
        new_dial = dial + spin_amt    
        zeros += new_dial // 100

    elif spin[0] == 'L':
        new_dial = dial - spin_amt
        zeros += -1 * (new_dial // 100)
        if new_dial % 100 == 0:
            zeros += 1 
        if dial == 0:
            zeros -= 1    
    dial = new_dial % 100

print("Final dial position:", dial)
print("Number of times dial hit 0:", zeros)
