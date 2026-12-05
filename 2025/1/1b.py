curr = 50
total = 0

with open("1.dat") as f:
    for line in f:
        direction = line[0]
        distance = int(line[1:])

        full_rotations = distance // 100
        remaining = distance % 100

        total += full_rotations

        if remaining > 0 and curr > 0:
            if direction == "R":
                if curr + remaining >= 100:
                    total += 1
            else:
                if curr - remaining <= 0:
                    total += 1

        if direction == "R":
            curr = (curr + remaining) % 100
        else:
            curr = (curr - remaining) % 100

print(total)