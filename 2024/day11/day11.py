day = '11'
is_sample = False

if is_sample:
    with open("2024/day{}/sample_input.txt".format(day), "r") as file:
        lines = file.read()
else:
    with open("2024/day{}/input.txt".format(day), "r") as file:
        lines = file.read()

stones = [int(x) for x in lines.split(" ")]

stone_dict = {}
for stone in stones:
    if stone in stone_dict:
        stone_dict[stone] += 1
    else:
        stone_dict[stone] = 1

def apply_rules(val):
    val_len = len(str(val))
    if val == 0:
        return [1]
    elif len(str(val)) % 2 == 0:
        return [int(val / 10**(val_len / 2)), int(val % 10**(val_len / 2))]
    else:
        return [val * 2024]

def blink():
    new_stone_dict = {}
    for stone in stone_dict.keys():
        new_stones = apply_rules(stone)
        for new_stone in new_stones:
            if new_stone in new_stone_dict:
                new_stone_dict[new_stone] += stone_dict[stone] 
            else:
                new_stone_dict[new_stone] = stone_dict[stone]
    return new_stone_dict

for i in range(25):
    print(i)
    stone_dict = blink()

total_stones = sum(stone_dict.values())

print(f"After 75 blinks, there are {total_stones} stones.")
