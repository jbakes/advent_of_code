from functools import reduce

day = '05'
is_sample = True

if is_sample:
    with open("2025/day{}/sample_input.txt".format(day), "r") as file:
        data = file.read()
else:
    with open("2025/day{}/input.txt".format(day), "r") as file:
        data = file.read()

ranges = [(int(x.split('-')[0]), int(x.split('-')[1])) for x in data.split('\n\n')[0].splitlines()]
ids = [int(x) for x in data.split('\n\n')[1].splitlines()]

print("Ranges:", ranges)
print("IDs:", ids)

ranges = sorted(ranges, key=lambda r: r[0])

for i in range(len(ranges) - 1):
    s1, e1 = ranges[i]
    s2, e2 = ranges[i + 1]
    if e1 + 1 >= s2:
        ranges[i + 1] = (s1, max(e1, e2))
        ranges[i] = None
ranges = [r for r in ranges if r is not None]
print("Merged Ranges:", ranges)


def check_id_in_ranges(id, ranges):
    for s, e in ranges:
        if s <= id <= e:
            return True
    return False

valid_ids = []
for id in ids:
    if check_id_in_ranges(id, ranges):
        valid_ids.append(id)

print(len(valid_ids))

tot_valid_ids = sum([x[1] - x[0] + 1 for x in ranges])
print("Total valid IDs in ranges:", tot_valid_ids)
