with open("input.txt") as f:
    f = list(f.read().strip())
order = list("roygbv" * 10000)
total = 0
pos = 0
for i in f:
    for o in range(pos + 1, len(order)):
        if i == order[o]:
            total += o - pos
            pos = order.index(i)
            break
print(total)


        