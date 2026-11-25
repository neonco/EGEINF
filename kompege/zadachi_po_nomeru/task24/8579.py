with open('24_8579.txt') as f:
    s = f.readline().strip()

print(set(s))
for d in '02468':
    s = s.replace(d, '0 0')
for d in '13579':
    s = s.replace(d, '1 1')

s = s.split()
s = [x for x in s if x[0] != x[-1]]
s = [len(x) for x in s]
print(max(s))
