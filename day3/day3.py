import numpy as np

data = []
with open("day3/day3_input.txt", 'r') as f:
    for i, line in enumerate(f.read().splitlines()):
        sent = []
        for ch in line:
            sent.append(ch)
        data.append(sent)  
data = np.array(data)

def simple_sq_mask(data, r, c, s):
    return data[r][c] == '#' and data[r+s][c] == '#' and data[r][c+s] == '#' and data[r+s][c+s] == '#'

def square_count(data):
    l, w = len(data), len(data[0])
    count = 0
    
    # Iteration over size
    for s in range(1,141):
    # Iterate over row col
        for r in range(l-s):
            for c in range(w-s):
                if simple_sq_mask(data, r, c, s):
                    count += 1
    return count

def tilt_square_count(data):
    cords = set()
    for r in range(len(data)):
        for c in range(len(data[0])):
            if data[r][c] == '#':
                cords.add((r,c))

    count = 0
    for rc1 in cords:
        r1, c1 = rc1
        for rc2 in cords:
            if rc1 == rc2:
                continue
            r2, c2 = rc2
            dr = rc2[0] - rc1[0]
            dc = rc2[1] - rc1[1]
            p3 = (r1+dc, c1-dr)
            p4 = (r2+dc, c2-dr)
            if p3 in cords and p4 in cords:
                count += 1
    return count // 4

print(f"Day3 sol part 1: {square_count(data)}")
print(f"Day3 sol part 2: {tilt_square_count(data)}")