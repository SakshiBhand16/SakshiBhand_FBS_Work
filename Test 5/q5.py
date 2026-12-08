a = [1, 2, 3, 4]
b = [3, 4, 5, 6]

union = []

for i in a:
    if i not in union:
        union += [i]

for i in b:
    if i not in union:
        union += [i]

print(union)