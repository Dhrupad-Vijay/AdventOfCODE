with open("day2/day2_input.txt", 'r') as f:
    data = [c for c in f.read().splitlines()]

def travel_dist(data):
    wp = {k:v for v,k in enumerate('roygbv')}
    init = 'r' ; dist = 0

    for w in data:
        if w == init:
            dist+=6
            continue
        dist += (wp[w] - wp[init])%6
        init = w
    return dist

def rearrange(data):
    wp = {k:v for v,k in enumerate('roygbv')}
    return sorted(data, key=lambda x: 6 if x=='r' else wp[x], reverse=True)

print(f"Day2 sol part 1: {travel_dist(data[0])}")
print(f"Day2 sol part 2: {travel_dist(rearrange(data[0]))}")