from cryptography.hazmat.primitives.ciphers.aead import AESGCM
import os


class AESEngine:
    """
    Simple AES-GCM encryption engine.
    """

    def __init__(self, key: bytes):
        if len(key) not in (16, 24, 32):
            raise ValueError("Key must be 128, 192, or 256 bits.")
        self._key = key
        self._aesgcm = AESGCM(key)

    def encrypt(self, plaintext: bytes, associated_data: bytes = None):
        # 96-bit nonce is recommended for AESGCM
        nonce = os.urandom(12)
        ciphertext = self._aesgcm.encrypt(nonce, plaintext, associated_data)
        return nonce, ciphertext

    def decrypt(self, nonce: bytes, ciphertext: bytes, associated_data: bytes = None):
        return self._aesgcm.decrypt(nonce, ciphertext, associated_data)
