with open("day4/day4_input.txt", 'r') as f:
    data = [c for c in f.read().splitlines()]
trial_inp = ['rgbrgbrgbr', '?rv', 'o??v???y', '??bg?v??', '??b?????', '???']

def barcode_inst(bar):
    inst_count = 0
    for length in range(1, len(bar)+1):
        pattern = [None] * length
        valid = True

        for j,ch in enumerate(bar):
            if ch != '?':
                mod_idx = j % length
                if pattern[mod_idx] is None:
                    pattern[mod_idx] = ch
                elif pattern[mod_idx] != ch:
                    valid = False
                    break
        if valid == True:
            inst_count+=len(pattern)
            break
    return inst_count

count = 0
full_bar = ''
for bar in data:
    count += barcode_inst(bar)
    full_bar += bar

print(f"Day4 sol part 1: {count}")
print(f"Day4 sol part 2: {barcode_inst(full_bar)}")