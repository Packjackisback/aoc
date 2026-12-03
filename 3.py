# naive: go line by line, get distance between all pairs, and test if there exists a square with that edge (don't check last line)

n = 0

with open("3.dat") as f:
    file = f.read().splitlines()
    for row in range(len(file)):
        p = []
        for col in range(len(file[row])):
            if file[row][col]=='#':
                p.append(col)
        pairs = [(p[col], p[j]) for col in range(len(p)) for j in range(col + 1, len(p))]

        for pair in pairs:
            dist = pair[1] - pair[0]
            if(row + dist < len(file)):
                if(file[row + dist][pair[1]] == '#' and file[row + dist][pair[0]] == '#'):
                    n+=1

    print(n) 




