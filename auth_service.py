import hashlib
import secrets


def hash_password(password: str, salt: str | None = None) -> dict:
    salt_value = salt or secrets.token_hex(16)
    digest = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt_value.encode("utf-8"), 100_000).hex()
    return {"salt": salt_value, "hash": digest}


def register_user(email: str, password: str) -> dict:
    if not email or "@" not in email:
        raise ValueError("Invalid email address")
    if len(password) < 12:
        raise ValueError("Password must be at least 12 characters")
    creds = hash_password(password)
    return {
        "email": email.strip().lower(),
        "status": "pending_verification",
        "password_hash": creds["hash"],
        "salt": creds["salt"],
    }
