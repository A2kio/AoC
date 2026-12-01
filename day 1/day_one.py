with open("input.txt", "r") as f:
    file = f.read()
    file = file.splitlines()
IdDict = {}
for i in file:
    if i in IdDict.keys(): IdDict[i] +=1
    else: IdDict[i] = 0
wow = sorted(IdDict.items(), key=lambda x: x[1])
sum = 1
for i in wow[:3]:
    sum *= int(i[0])
print(sum)