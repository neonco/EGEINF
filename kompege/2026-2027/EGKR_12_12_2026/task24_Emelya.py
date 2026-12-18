with open('24_33415.txt') as file:
    s = file.readline().strip()

print(s[:40])
# s = 'BCOOOBCOBCOOBC'


ind_bc = []
for i in range(len(s) - 1):
    if s[i] == 'B' and s[i+1] == 'C':
        ind_bc.append(i)

# print(ind_bc)
#
# print(sorted(set(ind_bc)))

lens = []
for l,r in zip(ind_bc,ind_bc[2999:]):
    lens.append(len(s[l:r]) + 2)

print(min(lens))