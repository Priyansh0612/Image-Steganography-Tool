import hmac
import hashlib

class Integrity:
    def __init__(self, key):
        self.key = key if isinstance(key, bytes) else key.encode()

    def generate_hmac(self, data):
        return hmac.new(self.key, data, hashlib.sha256).hexdigest()

    def verify_hmac(self, data, original_hmac):
        return hmac.compare_digest(self.generate_hmac(data), original_hmac)