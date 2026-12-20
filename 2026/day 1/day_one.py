with open("input.txt", "r") as f:
    file = f.read().splitlines()
    
def partOne():
    IdDict = {}
    for i in file:
        IdDict[i] = IdDict.get(i, 0) + 1
    result = 1
    for id_, _ in sorted(IdDict.items(), key=lambda kv: kv[1])[:3]:
        result *= int(id_)
    print(result)
def partTwo():
    IdDict = {}
    for i in file:
        IdDict[i] = IdDict.get(i, 0) + 1
    result = 1
    for id_, _ in sorted(IdDict.items(), key=lambda kv: kv[1], reverse=True)[:3]:
        result *= int(id_)
    print(result)
    return
partOne()
partTwo()