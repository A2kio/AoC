listPath = list("roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv")
with open("input.txt") as f:
    f = list(f.read())
movement = 0
i = 0

movementList = []
movementList.append(listPath[any(c for c in f )])