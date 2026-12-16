def f(x, end):
    if x == end:
        return 1
    if x > end:
        return 0
    if '1' in str(x):
        t = str(x)
        t = t.replace('1', '3')
        t = int(t)
        return f(x + 1, end) + f(t, end)
    else:
        return f(x + 1, end)

res = f(13, 35) * f(35, 72)
print(res)