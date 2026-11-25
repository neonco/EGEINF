def f(n):
    if n <= 9:
        return n
    return 2*(n+1) + f(n-4)

res = f(2027) - f(2026)
print(res)


# 1011