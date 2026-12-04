dic = dict()
with open("1.dat") as f:
    for line in f:
        if(line.strip() in dic):
            dic[line.strip()] += 1
        else:
            dic[line.strip()] = 1
print(dic)

sdic = dict(sorted(dic.items(), key=lambda item: item[1], reverse=True))

print(int(sdic.popitem()[0]) * int(sdic.popitem()[0]) * int(sdic.popitem()[0]))
