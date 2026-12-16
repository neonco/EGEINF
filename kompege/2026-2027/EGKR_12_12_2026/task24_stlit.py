with open('24_33415.txt') as file:
    s = file.readline().strip()

# print(set(s))

s = s.replace('BC', ' XX')
for a in 'ABCDEFGH':
    s = s.replace(a, 'A')

s = s.split()

res = 100000000000000
for i in range(len(s)):
    t = ''.join(s[i:i+2999])
    # print(t, t.count('XX'))
    if t.count('XX') == 2999:
        res = min(res, len(t)+2)

print(res)

# 180444