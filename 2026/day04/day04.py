from pathlib import Path


day = '04'
is_sample = False

input_name = "sample_input.txt" if is_sample else "input.txt"
with Path(__file__).with_name(input_name).open(encoding="utf-8") as file:
    lines = file.readlines()

def check_instruction_length(barcode, n):
    for m in range(n):
        m_set = set( barcode[i] for i in range(len(barcode)) if i % n == m and barcode[i] != '?' )
        if len(m_set) > 1:
            return False
    return True

def get_min_length(barcode):
    # only really need to check prime lengths, but this is easier to implement
    for n in range(1, len(barcode) + 1):
        if check_instruction_length(barcode, n):
            return n
    return len(barcode)

total_length = 0
for line in lines:
    barcode = line.strip()
    total_length += get_min_length(barcode)

print(f"Day {day} Part 1: {total_length}")

# Part 2
big_barcode = ''.join(line.strip() for line in lines)
total_length = get_min_length(big_barcode)

print(f"Day {day} Part 2: {total_length}")