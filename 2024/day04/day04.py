with open("2024/day04/input.txt", "r") as file:
    lines = file.readlines()

num_xmas = 0
for i, line in enumerate(lines):
    for j, char in enumerate(line.strip()):
        if char == 'A':
            # Check all four diagonal directions for 'M' and 'S'
            diagonals = [
                ((-1, -1), (1, 1)),  # up-left, down-right
                ((-1, 1), (1, -1)),  # up-right, down-left
            ]
            # Check for diagonals
            both_diags = True
            for (dx1, dy1), (dx2, dy2) in diagonals:
                x1, y1 = i + dx1, j + dy1
                x2, y2 = i + dx2, j + dy2
                if not ((0 <= x1 < len(lines) and 0 <= y1 < len(lines[x1].strip()) and
                    0 <= x2 < len(lines) and 0 <= y2 < len(lines[x2].strip()))):
                    both_diags = False
                elif not ((lines[x1][y1] == 'M' and lines[x2][y2] == 'S') or \
                    (lines[x1][y1] == 'S' and lines[x2][y2] == 'M')):
                    both_diags = False
            if both_diags:
                num_xmas += 1

print(f"Number of valid X-MAX: {num_xmas}")
