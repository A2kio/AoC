with open("input.txt") as f:
    f = f.read().replace("\n", "")
total =0

def good(code, x):
    g = [None] * x # multipling the code by the length
    for index,c in enumerate(code): #used for the index and characters
        if c == '?':
            continue
        if g[index%x] is None:
            g[index % x] = c
        if g[index%x] != c:
            return False

    return True

for x in range(1,len(f)+1): # used for the length of the barcode
    if good(f, x):
        total += x
        break

print(total)