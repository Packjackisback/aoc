

# brute force time
# guess at each spot, check at each spot

# try every one, if it doesn't work, move on to the next

# repeat guessed instructions snipped to length

import math

insts = ['r', 'o', 'y', 'g', 'b', 'v']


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

total = 0

with open("4.dat") as f:
    for line in f:
        total += solve(str(line).strip())
        print(total)
print(f"total= {total}")
