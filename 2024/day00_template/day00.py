day = '00'
is_sample = True

if is_sample:
    with open("2024/day{}/sample_input.txt".format(day), "r") as file:
        lines = file.readlines()
else:
    with open("2024/day{}/input.txt".format(day), "r") as file:
        lines = file.readlines()