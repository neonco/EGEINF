# s p1 v1 p2 v2 p3 v4
# 0 1  2  3  4  5  6     t - цель

def f(s, t, h=0):
    flag = (t % 2 == h % 2)
    if s <= 15:
        return flag
    if h > t:
        return False
    m = [
        f(s-2, t, h+1),
        f(s-5, t, h+1),
        f(s//2, t, h+1),
    ]
    if flag:
        return all(m)
    else:
        return any(m)

for s in range(16, 150+1):
    for t in range(8):
        if f(s, t):
            print(s, t)
            break