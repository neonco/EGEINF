pairs = []
for x in range(1, 1000):
    for y in range(1, 1000):
        pairs.append((x,y))

for a in range(0, 1000):
    for x, y in pairs:
        f = ((x + y) <= 27) or (y <= (x - 1)) or (y >= a)
        if not f:
            break
    else:
        print(a)

# 14