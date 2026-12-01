from itertools import product
import math
import itertools

day = '08'
is_sample = False

if is_sample:
    with open("2024/day{}/sample_input.txt".format(day), "r") as file:
        lines = file.readlines()
else:
    with open("2024/day{}/input.txt".format(day), "r") as file:
        lines = file.read()

data = lines.splitlines()
data = [list(i) for i in data]
mapping = {}
bounds = len(data[0])
for i in range(len(data)):
    for j in range(len(data[0])):
        mapping[(i, j)] = data[i][j]

if len(data[0]) != len(data):
    print("Area Not a Square! Tread with caution!")

antennaInfo = {}
for i in range(len(data)):
    for j in range(len(data[0])):
        if mapping[(i, j)] != ".":
            if mapping[(i, j)] not in antennaInfo:
                antennaInfo[mapping[(i, j)]] = [(i, j)]
            else:
                antennaInfo[mapping[(i, j)]].append((i, j))

locations = []
for key in antennaInfo:
    for pair in itertools.product(antennaInfo[key], repeat=2):
        if pair[0] != pair[1]:
            dX = pair[1][0] - pair[0][0]
            dY = pair[1][1] - pair[0][1]
            antinode0 = (pair[0][0]-dX, pair[0][1]-dY)
            if antinode0[0] >= 0 and antinode0[0] < bounds and antinode0[1] >= 0 and antinode0[1] < bounds:
                if antinode0 not in locations:
                    locations.append(antinode0)
            antinode1 = (pair[1][0]+dX, pair[1][1]+dY)
            if antinode1[0] >= 0 and antinode1[0] < bounds and antinode1[1] >= 0 and antinode1[1] < bounds:
                if antinode1 not in locations:
                    locations.append(antinode1)
print(f"Part 1 answer: {len(locations)}")
locations.sort()
print(locations)