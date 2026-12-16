def f(n):
    if n == 0:
        return '0'
    res = []
    while n > 0:
        res += [n%4]
        n //= 4
    return ''.join([str(x) for x in res])[::-1]

for n in range(1, 2000):
    t = f(n)
    if sum(int(x) for x in t) % 2 == 0:
        t = '31' + t + '02'
    else:
        dop = (n % 3) * 7
        t = '1' + t + f(dop)

    r = int(t, base=4)
    if r < 4528:
        print(n, t, r)

# 252