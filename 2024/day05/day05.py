day = '05'
is_sample = False

if is_sample:
    with open("2024/day{}/sample_input.txt".format(day), "r") as file:
        lines = file.readlines()
else:
    with open("2024/day{}/input.txt".format(day), "r") as file:
        lines = file.readlines()

rules = []
updates = []

# Process the input lines to separate rules and updates
proc_rules = True
for line in lines:
    if line.strip() == "":
        proc_rules = False
        continue
    if proc_rules:
        rules.append([int(i) for i in line.strip().split("|")])
    else:
        updates.append([int(i) for i in line.strip().split(",")])
    
    # Process the line as needed
if is_sample:
    print("Rules:")
    for rule in rules:
        print(rule)
    print("\nUpdates:")
    for update in updates:
        print(update)

print("\nValid updates:")
s = 0
invalid_updates = []
for update in updates:
    is_valid = True
    for rule in rules:
        if rule[0] in update and rule[1] in update:
            # print(f"Checking rule: {rule} for update: {update}")
            if update.index(rule[0]) > update.index(rule[1]):
                is_valid = False
    if is_valid:
        # print(f"Valid update: {update}")
        s += update[int((len(update) - 1) / 2) ]
    else:
        invalid_updates.append(update)

# print(f"Sum of valid updates: {s}")
print(f"Sum of valid updates: {s}\n")
s = 0
for update in invalid_updates:
    is_invalid = True
    while is_invalid:
        is_invalid = False
        for rule in rules:    
            if rule[0] in update and rule[1] in update:
                r0_ix = update.index(rule[0])
                r1_ix = update.index(rule[1])

                if update.index(rule[0]) > update.index(rule[1]):
                    # print(f"Invalid update: {update} due to rule: {rule}")
                    update[r0_ix] = rule[1]
                    update[r1_ix] = rule[0]
                    is_invalid = True
    # print(f"Fixed update: {update}")
    s += update[int((len(update) - 1) / 2) ]

print(f"Sum of fixed updates: {s}\n")