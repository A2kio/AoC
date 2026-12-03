with open("input.txt") as f:
    f = f.read().strip()
count = 0
BasementLevel = None
for y,x in enumerate(f, start=1):
    count += 1 if x == "(" else -1
    if count == -1 and BasementLevel == None:
        BasementLevel = y
print(BasementLevel)
print(count)