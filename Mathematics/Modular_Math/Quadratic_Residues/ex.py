p = 29
ints = [14, 6, 11]

def find_qr(x,p):
    for a in range(p):
        if (a**2) % p == x:
            return a

for a in ints:
    if a**((p-1)//2) % p == 1:
        print(f"{a} is a quadratic residue mod {p}")
        result = find_qr(a,p)
        break

print("flag : " + str(result))
                