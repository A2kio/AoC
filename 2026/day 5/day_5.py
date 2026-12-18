
with open("input.txt") as f:
    f = f.read().strip().replace("[", "").replace("]",' ').split()


print(f)

def runLine():
    val_variant = [0,]
    for x in range(91):
        for i in range(len(f)):
            val = val_variant[x]
            if len(f[i]) == 1 and any(ch for ch in f[i] if ch.isdigit()):
                if val == 0:
                    val = int(f[i])
                    val_variant.append(val)
                else:
                    new_val_str = f[i]
                    val_str = str(val)
                    val = int(str(val_str + new_val_str))
                    val_variant.append(val)
            elif f[i][0] == '*':
                multi_val = int(f[i][1:])
                val = int(val*multi_val)
                val_variant.append(val)
            elif f[i][0] == '/':
                sub_val = int(f[i][1:])
                val = val // sub_val
                val_variant.append(val)
            elif f[i][1:3:] == '->':
                val_A = f[i][0]
                val_B= f[i][-1]
                val = int(str(val).replace(val_A, val_B))
                val_variant.append(val)
            elif f[i] == 'bksp':
                if len(str(val)) == 1:
                    val = 0
                else:
                    val_str = str(val)
                    val = int(val_str[:len(val_str)-1:])
                val_variant.append(val)
            elif f[i] == 'oct':
                val = int(format(val, 'o'))
                val_variant.append(val)
        print(sum(set(val_variant)))

runLine()