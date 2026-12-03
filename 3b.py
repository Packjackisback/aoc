# ok naive: check between each pair anywhere?, calculate assuming that it is the top, so that it won't get the correct value otherwise

n = 0

with open("real.dat") as f:
    file = f.read().splitlines()
    p = []
    for row in range(len(file)):
        for col in range(len(file[row])):
            if file[row][col]=='#':
                p.append((row, col))
    pairs = []
    # for each p, add it to pairs if there exists one with row >= cur and col > cur
    for i in range(len(p)):
        point = p[i]
        for po in p[i:]:
            if(po[1] > point[1]):
                pairs.append((point, po))

    for pair in pairs:
        (pair0, pair1) = pair
        xdist = pair1[0] - pair0[0]
        ydist = pair1[1] - pair0[1]
        # check bounds
        if(ydist + pair1[0] < len(file) and pair0[1]-xdist >= 0):
            exp0 = (pair0[0] + ydist, pair0[1] - xdist)
            exp1 = (pair1[0] + ydist, pair1[1] - xdist)
            if(file[exp0[0]][exp0[1]] == '#' and file[exp1[0]][exp1[1]] == '#'):
                n += 1


    print(n)



#     .#...
#     ....#
#     .....
#     #....
#     ...#.

# 0,1  1,4
# 3,0  4,3

# xdist = 1-0 = 1
# ydist = 4-1 = 3



# obv distant in between, x diff is y diff between pairs?

# p[0][1][0] - p[0][0][0] = diff in row, then you can expect the next pair to begin first col-diff in row, and the col can be expected to be diff in col + first row

# 0,2  2,4   
# 2,0  4,2


# get all pairs that have a higher/same row, and higher col
