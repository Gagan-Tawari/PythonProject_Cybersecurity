from cryptography.fernet import Fernet

# Generate Key
def generate_key():
    key = Fernet.generate_key()
    with open("secret.key", "wb") as key_file:
        key_file.write(key)

# Load Key
def load_key():
    return open("secret.key", "rb").read()

# Encrypt File
def encrypt_file(file_path):
    key = load_key()
    cipher = Fernet(key)

    with open(file_path, "rb") as f:
        data = f.read()

    encrypted_data = cipher.encrypt(data)

    with open(file_path + ".enc", "wb") as f:
        f.write(encrypted_data)

# Decrypt File
def decrypt_file(file_path):
    key = load_key()
    cipher = Fernet(key)

    with open(file_path, "rb") as f:
        encrypted_data = f.read()

    decrypted_data = cipher.decrypt(encrypted_data)

    with open(file_path.replace(".enc", ""), "wb") as f:
        f.write(decrypted_data)

# Usage
generate_key()  # Run this once to create a key
encrypt_file("test.txt")  # Encrypt a file
decrypt_file("test.txt.enc")  # Decrypt the file
