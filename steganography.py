import cv2
import numpy as np
import hashlib

class Steganography:
    MAX_DATA_LENGTH = 1024 * 1024  # 1MB

    def __init__(self, image_path, seed):
        self.image = cv2.imread(image_path)
        if self.image is None:
            raise ValueError("Image not found")
            
        self.height, self.width, _ = self.image.shape
        self.total_bits = self.height * self.width * 3
        
        seed_bytes = seed.encode() if isinstance(seed, str) else seed
        self.seed = hashlib.sha256(seed_bytes).digest()[:4]
        self.prng = np.random.RandomState(int.from_bytes(self.seed, 'big'))

    def embed_data(self, data):
        binary_data = ''.join(format(byte, '08b') for byte in data)
        data_len = len(binary_data)
        
        flat_image = self.image.flatten()
        for i in range(32):
            flat_image[i] = (flat_image[i] & 0xFE) | int(format(data_len, '032b')[i])
        
        data_indices = 32 + self.prng.permutation(self.total_bits - 32)[:data_len]
        
        for i, bit in zip(data_indices, binary_data):
            flat_image[i] = (flat_image[i] & 0xFE) | int(bit)
        
        self.image = flat_image.reshape(self.height, self.width, 3)

    def extract_data(self):
        flat_image = self.image.flatten()
        length = int(''.join(str(flat_image[i] & 1) for i in range(32)), 2)
        
        data_indices = 32 + self.prng.permutation(self.total_bits - 32)[:length]
        binary_data = ''.join(str(flat_image[i] & 1) for i in data_indices)
        
        return bytes(int(binary_data[i:i+8], 2) for i in range(0, len(binary_data), 8))

    def save_image(self, output_path):
        cv2.imwrite(output_path, self.image)