import os
import binascii

# Generate a 32-byte (256-bit) random key
random_bytes = os.urandom(32)

# Convert the bytes to a hex string
new_jwt_secret_key = binascii.hexlify(random_bytes).decode('utf-8')
new_hashids_salt = new_jwt_secret_key # You can use the same method for Hashids salt

print(f"New JWT_SECRET_KEY: {new_jwt_secret_key}")
print(f"New HASHIDS_SALT: {new_hashids_salt}")