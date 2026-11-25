for a in range(1, 10000):
    for x in range(1, 1000000):
        f = not (x % 256 != 0) or (not ((x % a == 0) and (x % 128 == 0)) or (x % 512 == 0))
        if not f:
            break
    else:
        print(a)

# 256
