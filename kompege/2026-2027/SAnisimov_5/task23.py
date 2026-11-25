def f(n, end):
    if n == end:
        return 1
    if n > end:
        return 0
    return f(n+3, end) + f(n+4, end) + f(n*2, end)

res = f(1, 10) * f(10, 31) * f(31, 44)
print(res)

# 500