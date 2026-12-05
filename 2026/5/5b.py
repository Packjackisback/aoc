from collections import deque

def append(val, a):
    if val == 0:
        return a
    return int(str(val) + str(a))

def mult(val, a):
    return val * a

def div(val, a):
    return val // a

def replace(val, a, b):
    return int(str(val).replace(str(a), str(b)))

def octal(val):
    return int(oct(val)[2:])

def bksp(val):
    return val // 10


operations = []

with open("5.dat") as f:
    line = f.read().strip()[1:-1].split("] [")
    for op in line:
        if op == "oct":
            operations.append((octal,))
        elif op == "bksp":
            operations.append((bksp,))
        elif "->" in op:
            (a, b) = map(int, op.split("->"))
            operations.append((replace, a, b))
        elif op[0] == "*":
            operations.append((mult, int(op[1:])))
        elif op[0] == "/":
            operations.append((div, int(op[1:])))
        else:
            operations.append((append, int(op)))

reachable = {0}
queue = deque([0])

while queue:
    current = queue.popleft()
    for op in operations:
        if len(op) == 1:
            nxt = op[0](current)
        elif len(op) == 2:
            nxt = op[0](current, op[1])
        else:
            nxt = op[0](current, op[1], op[2])
        if nxt <= 9999 and nxt not in reachable:
            reachable.add(nxt)
            queue.append(nxt)

print(sum(reachable))