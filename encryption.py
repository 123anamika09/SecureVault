from cryptography.fernet import Fernet

def generate_key():
    """Generate and save an encryption key"""
    key = Fernet.generate_key()
    with open("key.key", "wb") as key_file:
        key_file.write(key)

def load_key():
    """Load the previously generated key"""
    return open("key.key", "rb").read()

def encrypt_file(filename):
    """Encrypt a file"""
    key = load_key()
    fernet = Fernet(key)
    with open(filename, "rb") as file:
        original = file.read()
    encrypted = fernet.encrypt(original)
    with open(filename, "wb") as encrypted_file:
        encrypted_file.write(encrypted)
    return f"✅ {filename} encrypted successfully."

def decrypt_file(filename):
    """Decrypt a file"""
    key = load_key()
    fernet = Fernet(key)
    with open(filename, "rb") as enc_file:
        encrypted = enc_file.read()
    decrypted = fernet.decrypt(encrypted)
    with open(filename, "wb") as dec_file:
        dec_file.write(decrypted)
    return f"🔓 {filename} decrypted successfully."
