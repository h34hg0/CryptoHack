from pwn import * # pip install pwntools
import json

from Crypto.Util.number import bytes_to_long, long_to_bytes
import base64
import codecs
import random

r = remote('socket.cryptohack.org', 13377, level = 'debug')

def json_recv():
    line = r.recvline()
    return json.loads(line.decode())

def json_send(hsh):
    request = json.dumps(hsh).encode()
    r.sendline(request)

ENCODINGS = [
    "base64",
    "hex",
    "rot13",
    "bigint",
    "utf-8",
]

def decoder(ENCODING, encoded):
    if ENCODING == "base64":
        return base64.b64decode(encoded).decode()
    elif ENCODING == "hex":
        return bytes.fromhex(encoded).decode()
    elif ENCODING == "rot13":
        return codecs.decode(encoded, 'rot_13')
    elif ENCODING == "bigint":
        return long_to_bytes(int(encoded, 16)).decode()
    elif ENCODING == "utf-8":
        return ''.join([chr(b) for b in encoded])

for i in range(100):
    received = json_recv()

    print("Received type: ")
    print(received["type"])
    print("Received encoded value: ")
    print(received["encoded"])
    
    to_send = {
        "decoded": decoder(received["type"], received["encoded"])
    }

    json_send(to_send)
    
received = json_recv()
flag = received["flag"]
print(flag)
