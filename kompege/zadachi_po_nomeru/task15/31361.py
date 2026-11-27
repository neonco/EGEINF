for a in range(1, 10000):
    for x in range(1, 10000):
        f = (x % 33 != 0) or (x % a == 0) or (x % 242 != 0)
        if f == 0:
            break
    else:
        print(a)

# 726