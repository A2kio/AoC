with open("input.txt") as f:
    f = f.read().splitlines()
Sheet = 0
ribbon = 0
for i in f:
    x,y,z = map(int, i.split("x"))
    num_one = x * y
    num_two = y * z
    num_three = x * z
    Sheet += (2* num_one + 2 *num_two + 2*num_three) + min(num_one, num_two, num_three)
    ribbonA, ribbonB = sorted((x,y,z))[:2]
    ribbon += 2*ribbonA + 2*ribbonB + (x*z*y)
print(Sheet)
print(ribbon)