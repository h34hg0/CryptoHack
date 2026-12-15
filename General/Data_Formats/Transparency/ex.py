from Crypto.Hash import SHA256
from Crypto.PublicKey import RSA

with open("transparency.pem", "rb") as f:
    key = RSA.import_key(f.read())

der_data = key.export_key(format="DER")

h = SHA256.new(der_data)
print(h.hexdigest())
