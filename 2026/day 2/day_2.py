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
def part_two(order, sequence):                # no [] defaults
    counts = {}
    for ch in sequence:
        counts[ch] = counts.get(ch, 0) + 1
    total = 0
    prev = 0                                  # robot starts on red
    for i in [0, 5, 4, 3, 2, 1]:              # r first, then v, b, g, y, o
        count = counts.get(order[i], 0)       # .get: g gives 0 instead of crashing
        if count == 0:
            continue                          # skip missing colors
        total += (i - prev - 1) % 6 + 1       # step onto this color
        total += 6 * (count - 1)              # full laps for the rest
        prev = i
    print(total)   



part_first(f, listPath)
part_two("roygbv", f)