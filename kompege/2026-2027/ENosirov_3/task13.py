def f(x, end, flag=0):
    if x == end and flag == 1:
        return 1
    if x > end or x == 9:
        return 0
    return f(x+1, end, flag) + f(x+3, end, flag) + f(x*2, end, flag+1)


print(f(2, 25))
