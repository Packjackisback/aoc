curr = 50
total = 0

with open("1.dat") as f:
    for line in f:
        if line[0] == "R":
            curr += int(line[1:]) % 100
        else:
            curr -= int(line[1:]) % 100
        print(f"Pre - {curr}")
        if curr < 0:
            curr = 100+curr
        if curr > 99:
            curr %= 100
        if curr==0:
            total+=1
print(total)