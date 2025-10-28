import hashlib

def hash_password(password):
    """Convert plain password into hashed form"""
    return hashlib.sha256(password.encode()).hexdigest()

def verify_password(stored_hash, entered_password):
    """Verify entered password against stored hash"""
    return stored_hash == hash_password(entered_password)
