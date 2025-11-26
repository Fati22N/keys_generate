from cryptography.fernet import Fernet

# Generate a new URL-safe base64-encoded 32-byte Fernet key
new_fernet_key = Fernet.generate_key().decode('utf-8')

print(f"New FERNET_SECRET_KEY: {new_fernet_key}")