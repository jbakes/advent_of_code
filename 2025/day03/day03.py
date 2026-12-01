day = '03'
is_sample = False

if is_sample:
    with open("2025/day{}/sample_input.txt".format(day), "r") as file:
        lines = file.readlines()
else:
    with open("2025/day{}/input.txt".format(day), "r") as file:
        lines = file.readlines()

batteries = [list(line.strip()) for line in lines]

def get_joltage(battery):
    joltage = 0
    b = battery.copy()
    print("Battery:", b)
    for i in range(0, 12):
        if i == 11:
            b2 = b
        else:
            b2 = b[0: -11 + i]
        b2 = b2.copy()
        # print("  Step", i, "remaining battery:", b2)
        b2.sort()
        hv = b2[-1]
        # print("    Highest value digit:", hv)
        b = b[b.index(hv) + 1:]
        new_joltage = int(hv) * 10 ** (11 - i)
        # print("    Adding to joltage:", new_joltage)
        joltage += new_joltage
    # print("  Total joltage for this battery:", joltage)
    return joltage

total_joltage = 0
for batt in batteries:
    joltage = get_joltage(batt)
    # print("Battery:", batt, "Joltage:", joltage)
    total_joltage += joltage
print("Total joltage from all batteries:", total_joltage)