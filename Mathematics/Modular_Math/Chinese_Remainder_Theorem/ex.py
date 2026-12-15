a = [2, 3, 5]
m = [5, 11, 17]

M = m[0] * m[1] * m[2]
Mi = []
for i in range(3):
    Mi.append(M // m[i])

yi = []
for i in range(3):
    yi.append(pow(Mi[i], -1, m[i]))

x = 0
for i in range(3):
    x += (a[i] * Mi[i] * yi[i]) % M
x = x % M

print(x) # flag

