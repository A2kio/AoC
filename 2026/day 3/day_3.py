with open("input.txt") as f:
    f = list(f.read().strip().splitlines())
total = 0
for y in range(len(f)):
    listOfX = []
    for x in range(len(f[y])):
        if f[y][x] == '#':
            for X in listOfX:
                dist = abs((x - X))
                if y+dist < len(f) and X-dist < len(f[y]):
                    if f[y+dist][X] == '#' and f[y+dist][x] == '#':
                        total += 1
            listOfX.append(x)
    dist = 0
print(total)
