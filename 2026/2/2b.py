vals = {
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5
}

def key(c):
    match c:
        case 'r':
            return 0
        case 'v':
            return 1
        case 'b':
            return 2
        case 'g':
            return 3
        case 'y':
            return 4
        case 'o':
            return 5
        case _:
            return 6

curr = 0
total = 0
# if next is greater then add next - curr and set curr to next
# if next is less or equal then add 6 - (curr - next)

with open("2.dat") as f:
    st = next(f).strip()
    st = sorted(st, key=key)

    for char in st:
        val = vals.get(char)
        if val > curr:
            total += val - curr
        else:
            total += 6 - (curr - val)
        curr = val

# rvbgyo is the order



print(total)
