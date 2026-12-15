from Crypto.PublicKey import RSA

key = RSA.import_key(open('./privacy_enhanced_mail.pem').read())
print(key.d)