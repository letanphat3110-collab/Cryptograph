import os
FLAG = open("flag.txt", "rb").read().strip()
key = os.urandom(4)

def xor(data, key):
    return bytes(b ^ key[i % len(key)] for i,b in enumerate(data))

print(xor(FLAG, key).hex())