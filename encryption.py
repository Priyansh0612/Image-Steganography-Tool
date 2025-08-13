from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
from Crypto.Util.Padding import pad
from Crypto.Protocol.KDF import PBKDF2
import base64

class Encryption:
    def __init__(self, password):
        self.salt = get_random_bytes(16)
        self.key = PBKDF2(password.encode(), self.salt, dkLen=32, count=1000000)

    def encrypt(self, data):
        if not data:
            raise ValueError("Data cannot be empty")
        
        cipher = AES.new(self.key, AES.MODE_CBC)
        ciphertext = cipher.encrypt(pad(data.encode(), AES.block_size))
        return base64.b64encode(cipher.iv + ciphertext).decode()