with open("input.txt") as f:
    f = list(f.read().strip().splitlines())



total = 0
dist = 0
prev = 0
listSquare = []
for y in range(len(f)):
    for x in range(len(f[y])):
        if f[y][x] == '#':
            dist = abs((x - prev)) + 1
            prev = x
    listSquare.append(dist)
    print(listSquare)
    
    dist = 0

print(total)