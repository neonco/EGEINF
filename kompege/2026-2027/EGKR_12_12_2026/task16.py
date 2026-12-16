from functools import lru_cache, cache

@cache
def f(n):
    if n <= 2:
        return 2
    return f(n-1) + f(n-2) + (-1)**n * n

for i in range(1, 2040):
    f(i)

res = f(2034) - f(2033) - f(2031) - f(2030)
print(res)