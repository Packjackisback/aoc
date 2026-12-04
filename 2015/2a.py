total = 0
with open("2.dat") as f:
    for line in f.readlines():
        (l,w,h) = map(int, line.split("x"))
        total += 2*l*w + 2 * w * h + 2 * h * l
        total += min(l*w, w*h, h*l)
print(total)
