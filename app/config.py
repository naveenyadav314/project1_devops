import os
import base64


class Config:
    # Flask secret key (for sessions)
    SECRET_KEY = os.environ.get("SECRET_KEY", "dev-secret-key")

    # Encryption key (32 bytes for AES-256)
    # In production, set ENCRYPTION_KEY as base64 string in env.
    _env_key = os.environ.get("ENCRYPTION_KEY")

    if _env_key:
        ENCRYPTION_KEY = base64.b64decode(_env_key)
    else:
        # DEV fallback: fixed key (not for production)
        ENCRYPTION_KEY = b"0" * 32  # 32 bytes
