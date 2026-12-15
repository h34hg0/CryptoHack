enc = bytes.fromhex('73626960647f6b206821204f21254f7d694f7624662065622127234f726927756d')

for b in range(256):
    flag = bytes(x ^ b for x in enc)
    if b'crypto' in flag:
        print(flag.decode())

