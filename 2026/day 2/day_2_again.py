with open("input.txt") as f:
    f = list(f.read().strip())
order = list("roygbv" * 10000)
total = 0
prev = 0
for x in f:
    for y in range(prev+1, len(order)):
        if x == order[y]:
            total += y - prev
            prev = y
            break
print(total)


cout = "roygbv"[::-1]
charset = {}
for x in f:
    charset[x] = charset.get(x, 0) + 1
for r in cout:
    if r in charset.keys():
        value = charset.get(r)
        charset[r] = value * cout.index(r)
        print(charset)