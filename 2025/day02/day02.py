day = '02'
is_sample = False

if is_sample:
    with open("2025/day{}/sample_input.txt".format(day), "r") as file:
        lines = file.read()
else:
    with open("2025/day{}/input.txt".format(day), "r") as file:
        lines = file.read()

data = [(int(s.split('-')[0]), int(s.split('-')[1])) for s in lines.strip().split(',')]

def check_id(n, id):
    if len(str(id)) == n:
        return False
    if len(str(id)) % n != 0:
        return False
    num_str = len(str(id)) // n
    first_chunk = str(id)[0:n]

    for i in range(1,num_str):
        # chunk lenght is n, there are num_str chunks
        chunk = str(id)[i*n: (i+1)*n]
        if chunk != first_chunk:
            return False
    
    return True

sum = 0
for pair in data:
    start = pair[0]
    end = pair[1]
    for i in range(start, end + 1):
        for test_len in range(1,6):
            if check_id(test_len, i):
                sum += i
                # print( i, "is valid")
                break

print("Sum of all valid IDs:", sum)