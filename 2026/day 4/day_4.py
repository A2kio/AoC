with open("input.txt") as f:
    f = f.read().splitlines()

total = 0 
def good(code, x):
    g = [None] * x # multipling the code by the length
    for index,c in enumerate(code): #used for the index and characters
        if c == '?':
            continue
        if g[index%x] is None:
            g[index % x] = c
        if g[index%x] != c:
            return False
    print(g)
    return True
for y in f:
    for x in range(1,len(y)+1): # used for the length of the barcode
        if good(y, x):
            total += x
            break

print(total)
