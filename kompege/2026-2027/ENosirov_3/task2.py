from itertools import product

for x, y, z, w in product(range(2), repeat=4):
    f = ((not x or y) and (w != z)) or (x and z)
    if f == 0:
        print(w, z, y, x, f)


# wzyx