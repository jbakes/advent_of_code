from itertools import product
import math

day = '09'
is_sample = False

if is_sample:
    with open("2024/day{}/sample_input.txt".format(day), "r") as file:
        lines = file.read()
else:
    with open("2024/day{}/input.txt".format(day), "r") as file:
        lines = file.read()

data = [ int(i) for i in lines.strip()]
data.append(0)

hd = [(i, data[2*i], data[2*i+1]) for i in range(int(len(data) / 2)) ]

def build_fs(hd):
    fs = []
    i = 0
    while i < len(hd):
        file_len = hd[i][1]
        space_len = hd[i][2]
        
        fs += [hd[i][0]] * file_len 
        fs += ['.'] * space_len

        i += 1
    return fs

def move_file(hd, from_i, to_i):
    to_loc = hd[to_i]
    from_loc = hd[from_i]

    if to_loc[2] < from_loc[1]:
        # Can move entire file
        print("Can't move file")
        return
    
    hd[to_i] = (to_loc[0], to_loc[1], 0)
    hd.insert( to_i + 1, (from_loc[0], from_loc[1], to_loc[2] - from_loc[1]) )
    hd[from_i] = (hd[from_i][0], hd[from_i][1], hd[from_i][2] + from_loc[1] + from_loc[2])  
    hd.pop(from_i+1)
    return hd

# fs = build_fs(hd)
# print(build_fs(hd))
# hd = move_file(hd, 9, 0)
# print(build_fs(hd))

i = len(hd) - 1
while i > 0:
    for j in range(i):
        # print('Looking to move id {}. {} -> {}'.format(hd[i][0], i, j))

        if hd[i][1] <= hd[j][2]:
            # print(f"Moving file {hd[i]} to space {hd[j]}")
            hd = move_file(hd, i, j)
            # print(build_fs(hd))
            i += 1
            break
    i -= 1

# print("Final file system:")
# print(''.join([str(c) for c in build_fs(hd)]))

fs = build_fs(hd)
sum = 0
for i in range(len(fs)):
    if fs[i] != '.':
       sum += fs[i] * i 

print(sum)