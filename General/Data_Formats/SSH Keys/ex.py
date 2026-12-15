from Crypto.PublicKey import RSA

key = RSA.import_key(open('./bruce_rsa.pub').read())
print(key.n)