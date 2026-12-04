

# brute force time
# guess at each spot, check at each spot

# try every one, if it doesn't work, move on to the next

# repeat guessed instructions snipped to length

import math

insts = ['r', 'o', 'y', 'g', 'b', 'v']


def solve(guessed, actual):
    if len(guessed) > len(actual):
        return -1

    if test(guessed, actual):
        return len(guessed)

    best = -1
    for letter in insts:
        result = solve(guessed + letter, actual)
        if result != -1 and (best == -1 or result < best):
            best = result

    return best



def test(guessed, actual):
    if(guessed==""): 
        return False
    possible = (guessed * math.ceil(len(actual) / len(guessed)))[:len(actual)]
    for i in range(len(actual)):
        if possible[i] != actual[i] and actual[i]!="?":
            return False
    return True

total = 0

with open("4.dat") as f:
    for line in f:
        total += solve("", str(line).strip())
        print(total)
print(f"total= {total}")
