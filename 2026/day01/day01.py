from pathlib import Path


day = '01'
is_sample = False

input_name = "sample_input.txt" if is_sample else "input.txt"
with Path(__file__).with_name(input_name).open(encoding="utf-8") as file:
    lines = file.readlines()

vals = [int(line.strip()) for line in lines]

vals.sort()

val_counts = {}
for val in vals:
    if val not in val_counts:
        val_counts[val] = 0
    val_counts[val] += 1

counts_sorted = sorted(val_counts.items(), key=lambda x: x[1], reverse=True)

upper_product = counts_sorted[0][0] * counts_sorted[1][0] * counts_sorted[2][0]
print(f"Day {day} Part 1: {upper_product}")

# Part 2: Get the product of the three lowest values
lower_product = counts_sorted[-1][0] * counts_sorted[-2][0] * counts_sorted[-3][0]
print(f"Day {day} Part 2: {lower_product}")