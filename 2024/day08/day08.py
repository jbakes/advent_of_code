from itertools import product
import math

day = '08'
is_sample = False

if is_sample:
    with open("2024/day{}/sample_input.txt".format(day), "r") as file:
        lines = file.readlines()
else:
    with open("2024/day{}/input.txt".format(day), "r") as file:
        lines = file.readlines()

height = len(lines)
width = len(lines[0].strip())

antennas = {}
for ix, line in enumerate(lines):
    for iy, spot in enumerate(line.strip()):
        if spot != '.':
            if spot in antennas:
                # the coordinate of spot in lines
                antennas[spot].append( (ix,iy) )
            else:
                antennas[spot] = [(ix,iy)]

def reduce_fraction(numerator, denominator):
    gcd = math.gcd(numerator, denominator)
    return (numerator // gcd, denominator // gcd)

def get_antinodes(height, width, frequency_coords):
    antinodes = set()
    for ix, coord_a in enumerate(frequency_coords):
        for coord_b in frequency_coords[ix+1:]:
            a_x, a_y = coord_a
            b_x, b_y = coord_b

            antinode_a = (2 * a_x - b_x, 2 * a_y - b_y)
            antinode_b = (2 * b_x - a_x, 2 * b_y - a_y)

            if 0 <= antinode_a[0] < height and 0 <= antinode_a[1] < width:
                antinodes.add(antinode_a)

            if 0 <= antinode_b[0] < height and 0 <= antinode_b[1] < width:
                if antinode_b[1] == 50:
                    print(f"The height is {height}, width is {width}")
                    print(f"Adding antinode at {antinode_b} from coords {coord_a} and {coord_b}")
                antinodes.add(antinode_b)
    
    return antinodes

def get_antinodes_two(height, width, frequency_coords):
    antinodes = set()
    for ix, coord_a in enumerate(frequency_coords):
        for coord_b in frequency_coords[ix+1:]:
            a_x, a_y = coord_a
            b_x, b_y = coord_b

            delta_x = b_x - a_x
            delta_y = b_y - a_y

            delta_x_reduced, delta_y_reduced = reduce_fraction(delta_x, delta_y)

            curr_antinode = coord_a

            while 0 <= curr_antinode[0] < height and 0 <= curr_antinode[1] < width:
                antinodes.add(curr_antinode)
                curr_antinode = (curr_antinode[0] - delta_x_reduced, curr_antinode[1] - delta_y_reduced)

            curr_antinode = coord_a

            while 0 <= curr_antinode[0] < height and 0 <= curr_antinode[1] < width:
                antinodes.add(curr_antinode)
                curr_antinode = (curr_antinode[0] + delta_x_reduced, curr_antinode[1] + delta_y_reduced)

    return antinodes

antinodes = set()
num_antinodes = 0

for freq in antennas:
    new_antinodes = get_antinodes_two( height, width, antennas[freq] )
    antinodes.update(new_antinodes)
    # print(f"Frequency {freq} at coordinates {antennas[freq]} generates antinodes {new_antinodes}")
    num_antinodes += len(new_antinodes)

# print(antennas)
print(f"Total number of antinodes: {len(antinodes)}")

# print("Antinodes at positions:")
# for antinode in sorted(antinodes):
#     print(antinode)
