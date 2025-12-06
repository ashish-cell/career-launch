import hashlib

def hash_password(raw: str) -> str:
    """
    Hash a password using SHA-256.
    """
    return hashlib.sha256(raw.encode("utf-8")).hexdigest()

def verify_password(raw: str, hashed: str) -> bool:
    """
    Compare raw password to hashed password.
    """
    return hash_password(raw) == hashed
