import os
FLAG = b'CTF{W3lc0me_t0_CTF}'
key = os.urandom(4)

def xor(data, key):
    return bytes(b ^ key[i % len(key)] for i,b in enumerate(data))

c= xor(FLAG, key)
with open("../public/output.txt", "w") as f:
    f.write(c.hex())

print("key:", key.hex())
print("Ciphertext:", c.hex())