# edit-fix-1: Kruskal + union-find MST solver (comment only, no logic change)
import os
I = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
O = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
i = os.listdir(I)[0]
d = open(I + '/' + i, 'rb').read().split()
nums = list(map(int, d))
n = nums[0]
m = nums[1]
e = [(nums[k + 2], nums[k], nums[k + 1]) for k in range(2, 3 * m + 2, 3)]
e.sort()
p = list(range(n))
s = [1] * n
t = 0
c = 0
# edit-fix-2: Kruskal main loop, union by size, stop at n-1 edges (comment only)
for w, u, v in e:
    x = u
    while p[x] != x:
        p[x] = p[p[x]]
        x = p[x]
    y = v
    while p[y] != y:
        p[y] = p[p[y]]
        y = p[y]
    if x != y:
        if s[x] < s[y]:
            x, y = y, x
        p[y] = x
        s[x] += s[y]
        t += w
        c += 1
        if c == n - 1:
            break
r = t if c == n - 1 else -1
os.makedirs(O, exist_ok=True)
open(O + '/' + i[:-3] + '.out', 'w').write(str(r) + '\n')
