# test input
# data = [57 ,57 ,55 ,57 ,76 ,78 ,57 ,45 ,43 ,78 ,43 ,76 ,43 ,78 ,57 ,45 ,57 ,76 ,43 ,43 ,76]

with open("day1/day1_input.txt", "r") as f:
    data = [int(line) for line in f.read().splitlines()]

max_dict = {}
prod = 1
for i in data:
    if i not in max_dict:
        max_dict[i] = 0
    max_dict[i] += 1

sorted_dict = sorted(max_dict.items(), key=lambda x: x[1], reverse=False)
print(sorted_dict[:3])
for j in sorted_dict[:3]:
    prod = prod * j[0]
print(prod)
