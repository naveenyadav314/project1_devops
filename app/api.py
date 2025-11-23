from flask import Blueprint, request, jsonify, current_app
import base64
import json

from .crypto_engine.aes_engine import AESEngine
from .crypto_engine.benchmark import run_benchmark

api_bp = Blueprint("api", __name__)


def get_engine():
    key = current_app.config["ENCRYPTION_KEY"]
    return AESEngine(key)


@api_bp.route("/encrypt", methods=["POST"])
def encrypt():
    data = request.get_json(force=True)

    plaintext = data.get("plaintext", "")
    associated_data = data.get("aad", "")

    engine = get_engine()

    nonce, ciphertext = engine.encrypt(
        plaintext.encode("utf-8"),
        associated_data.encode("utf-8") if associated_data else None,
    )

    return jsonify(
        {
            "nonce": base64.b64encode(nonce).decode("utf-8"),
            "ciphertext": base64.b64encode(ciphertext).decode("utf-8"),
        }
    )


@api_bp.route("/decrypt", methods=["POST"])
def decrypt():
    data = request.get_json(force=True)

    nonce_b64 = data.get("nonce")
    ciphertext_b64 = data.get("ciphertext")
    associated_data = data.get("aad", "")

    if not nonce_b64 or not ciphertext_b64:
        return jsonify({"error": "nonce and ciphertext are required"}), 400

    try:
        nonce = base64.b64decode(nonce_b64)
        ciphertext = base64.b64decode(ciphertext_b64)
    except Exception:
        return jsonify({"error": "Invalid base64 data"}), 400

    engine = get_engine()

    try:
        plaintext_bytes = engine.decrypt(
            nonce,
            ciphertext,
            associated_data.encode("utf-8") if associated_data else None,
        )
        plaintext = plaintext_bytes.decode("utf-8")
    except Exception as e:
        return jsonify({"error": f"Decryption failed: {str(e)}"}), 400

    return jsonify({"plaintext": plaintext})


@api_bp.route("/benchmark", methods=["POST"])
def benchmark():
    data = request.get_json(force=True)

    n = int(data.get("operations", 1000))
    workers = int(data.get("workers", 4))
    payload_size = int(data.get("payload_size", 1024))

    key = current_app.config["ENCRYPTION_KEY"]

    result = run_benchmark(key=key, n=n, workers=workers, payload_size=payload_size)

    return jsonify(result)
