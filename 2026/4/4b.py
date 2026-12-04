def solve(actual):
    n = len(actual)

    for p in range(1, n + 1):
        pattern = [None] * p
        valid = True

        for i, char in enumerate(actual):
            if char == "?":
                continue

            slot = i % p
            if pattern[slot] is None:
                pattern[slot] = char
            elif pattern[slot] != char:
                valid = False
                break

        if valid:
            return p

    return -1

with open("4.dat") as f:
    line = "".join(f.readlines()).replace("\n", "")
    print(solve(str(line).strip()))
