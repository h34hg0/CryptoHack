enc = bytes.fromhex('0e0b213f26041e480b26217f27342e175d0e070a3c5b103e2526217f27342e175d0e077e263451150104')

guess = b''
for b, x in zip(enc[:len(b'crypto{')], b'crypto{'):
    guess += bytes([b ^ x])

# print(guess.decode())

key = guess +b'y' # key = b'myXORkey'

flag = b''
i = 0
for b in enc:
    flag += bytes([b ^ key[i % len(key)]])
    i += 1

print(flag.decode())