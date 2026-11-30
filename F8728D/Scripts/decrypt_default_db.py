import sys, zlib
from hashlib import sha256
from Crypto.Cipher import AES

key = sha256(b'f8728dv3.0').digest()[:32]
iv  = sha256(b'ZTE%FN$GponNJ025').digest()[:16]

inp, outp = sys.argv[1], sys.argv[2]

with open(inp, 'rb') as f:
    raw = f.read()

aes = AES.new(key, AES.MODE_CBC, iv)
pt = aes.decrypt(raw[72:])
dec = zlib.decompress(pt[72:]).decode('utf-8', errors='replace')

with open(outp, 'w') as f:
    f.write(dec)
