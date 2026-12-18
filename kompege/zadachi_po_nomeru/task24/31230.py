from collections import Counter

s = open('24_31230.txt').readline().strip()

print(Counter(s))
s = s.replace('ABC', ' ABC')
s = s.split()
# print(s[:1000])
res = []
for i in range(1, len(s)-109):
    t = ''.join(s[i:i+109])+'ABC'
    res.append((len(t), t))

print(min(res))

# 467
