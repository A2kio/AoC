import collections

listPath = list("roygbv" * 1000)
with open("input.txt") as f:
    f = list(f.read().strip())


def part_first(order = [], sequence = []):
    total = 0
    prev = 0
    for z in f:
        for x in range(prev + 1, len(listPath)):
            if listPath[x] == z:
                total += x - prev
                prev = x
                break
    print(total)
    """Diffrent approach"""
    for c in f:
        current = listPath.index(c)
        if current > prev:
            total += current - prev
        else:
            total += (6+ current) - prev
        prev = current
    print(total)
    return
def part_two(order, sequence):                
    counts = {}
    for ch in sequence:
        counts[ch] = counts.get(ch, 0) + 1
    total = 0
    prev = 0                                  
    for i in [0, 5, 4, 3, 2, 1]:              
        count = counts.get(order[i], 0)       
        if count == 0:
            continue                          
        total += (i - prev - 1) % 6 + 1       
        total += 6 * (count - 1)             
        prev = i
    print(total)   



part_first(f, listPath)
part_two("roygbv", f)