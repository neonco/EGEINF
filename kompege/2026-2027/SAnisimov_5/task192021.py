from functools import cache

@cache
def f(s, t, h=0):
    flag = h%2 == t%2
    if s <= 30:
        return flag
    if h > t:
        return False
    m = [
        f(s-4, t, h+1),
        f(s-11, t, h+1),
        f(s//3, t, h+1),
    ]
    return all(m) if flag else any(m)


for s in range(31, 100000):
    for t in range(6):
        if f(s, t):
            print(s, t)
            break

# 19   93
# 20   97 98
# 21   101