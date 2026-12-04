total = 0
with open("2.dat") as f:
    for line in f.readlines():
        sides = list(map(int, line.split("x")))
        sides.sort()
        total+=sides[0]+sides[0]+sides[1]+sides[1]
        total+=sides[0]*sides[1]*sides[2]
print(total)
