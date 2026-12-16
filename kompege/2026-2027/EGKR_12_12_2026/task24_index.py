with open('24_33415.txt') as file:
    s = file.readline().strip()

m = []
for i in range(len(s)-1):
    if s[i] + s[i+1] == 'BC':
        m.append(i)

res = 1111111111111
for i in range(len(m)-2999):
    res = min(res, m[i+2999] - m[i] + 2)

print(res)

# 180444