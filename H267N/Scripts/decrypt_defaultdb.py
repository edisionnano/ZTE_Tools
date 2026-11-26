import struct, sys, zlib, hashlib
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

KEYS = [("H267NCYTAkey", "H267NCYTAIV"), ("H267NV1_Comcable_Key", "H267NV1_Comcable_IV")]

def chunks(d):
    p = 60
    while True:
        _, n, more = struct.unpack(">3I", d[p:p+12])
        yield d[p+12:p+12+n]
        p += 12 + n
        if not more:
            return

def decode(data):
    for k, i in KEYS:
        key = hashlib.sha256(k.encode()).digest()
        iv = hashlib.sha256(i.encode()).digest()[:16]
        c = Cipher(algorithms.AES(key), modes.CBC(iv)).decryptor()
        inner = c.update(b"".join(chunks(data))) + c.finalize()
        try:
            return b"".join(zlib.decompress(x) for x in chunks(inner))
        except zlib.error:
            pass

if __name__ == "__main__":
    open(sys.argv[2], "wb").write(decode(open(sys.argv[1], "rb").read()))
