import base64

from app import create_app
from app.crypto_engine.aes_engine import AESEngine


def test_encrypt_decrypt_roundtrip():
    key = b"1" * 32  # AES-256
    engine = AESEngine(key)

    plaintext = b"Hello, world!"
    nonce, ciphertext = engine.encrypt(plaintext)
    decrypted = engine.decrypt(nonce, ciphertext)

    assert decrypted == plaintext


def test_app_encryption_decryption_client():
    app = create_app()
    app.config["ENCRYPTION_KEY"] = b"2" * 32

    client = app.test_client()

    # Encrypt
    enc_resp = client.post("/api/encrypt", json={"plaintext": "test123"})
    assert enc_resp.status_code == 200
    enc_data = enc_resp.get_json()

    nonce = enc_data["nonce"]
    ciphertext = enc_data["ciphertext"]

    # Decrypt
    dec_resp = client.post(
        "/api/decrypt", json={"nonce": nonce, "ciphertext": ciphertext}
    )
    assert dec_resp.status_code == 200
    dec_data = dec_resp.get_json()

    assert dec_data["plaintext"] == "test123"
