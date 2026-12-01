from pathlib import Path


day = '01'
is_sample = True

input_name = "sample_input.txt" if is_sample else "input.txt"
with Path(__file__).with_name(input_name).open(encoding="utf-8") as file:
    lines = file.readlines()
