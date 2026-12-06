c = bytes.fromhex(open("../public/output.txt").read().strip())
known = b'CTF{'
key = bytes([c[i] ^ known[i] for i in range(len(known))])

FLAG = bytes([c[i] ^ key[i % len(key)] for i in range(len(c))])

print("key:", key.hex())
print("FLAG:", FLAG.decode())