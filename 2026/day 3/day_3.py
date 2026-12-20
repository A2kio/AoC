with open("input.txt") as f:
    f = list(f.read().strip().splitlines())

def partOne():
    squares = 0
    for y in range(len(f)):
        listofX = []
        for x in range(len(f[y])):
            if f[y][x] == '#':
                for X in listofX:
                    dist = abs(x - X)
                    if y+dist < len(f):
                        if f[y+dist][X] == '#' and f[y+dist][x] == '#':
                            squares += 1
                listofX.append(x)
    print(squares)
    return

def partTwo():
    total = 0 
    listOfX = []
    for y in range(len(f)):
            for x in range(len(f[y])):
                if f[y][x] == '#':
                    listOfX.append((y,x))
    print(listOfX)
    
    for pair in listOfX:
        for pairsecond in listOfX:
            if pair == pairsecond:
                continue
            dy = pairsecond[0] - pair[0]
            dx = pairsecond[1] - pair[1]
            if 0 <= (pairsecond[0] + dx) < len(f) and 0 <= (pairsecond[1] - dy) < len(f[0]) and 0 <= (pair[0] + dx) < len(f) and 0 <= (pair[1] - dy) < len(f[0]):
                if f[pairsecond[0] + dx][pairsecond[1] - dy] == '#' and f[pair[0] + dx][pair[1] - dy] == '#':
                    total += 1
    print(total // 4)
    return
partOne()
partTwo()