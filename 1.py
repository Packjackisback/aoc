dic = dict()
while True:
    a=input()
    if(a == ""):
        break
    if(a in dic):
        dic[a] += 1
    else:
        dic[a] = 1
print(dic)

sdic = dict(sorted(dic.items(), key=lambda item: item[1], reverse=True)) # remove the reverse for part 1

print(int(sdic.popitem()[0]) * int(sdic.popitem()[0]) * int(sdic.popitem()[0]))
