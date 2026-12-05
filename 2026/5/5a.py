# brute force 

from itertools import chain, product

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

outcomes = set()

for presses in chain.from_iterable(product(operations, repeat=r) for r in range(4)):
    current = 0
    for op in presses:
        if len(op) == 1:
            current = op[0](current)
        elif len(op) == 2:
            current = op[0](current, op[1])
        elif len(op) == 3:
            current = op[0](current, op[1], op[2])
    outcomes.add(current)

print(sum(outcomes))