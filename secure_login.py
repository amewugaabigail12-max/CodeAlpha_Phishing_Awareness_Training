# Secure Login Example
# Demonstrates safer password handling and login attempt protection.

import getpass
import hashlib
import os

USERNAME = "admin"
MAX_ATTEMPTS = 3

SALT = os.urandom(16)
PASSWORD = "StrongPassword123!"

PASSWORD_HASH = hashlib.pbkdf2_hmac(
    "sha256",
    PASSWORD.encode(),
    SALT,
    100000
)

attempts = 0

while attempts < MAX_ATTEMPTS:
    username = input("Username: ")
    password = getpass.getpass("Password: ")

    password_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode(),
        SALT,
        100000
    )

    if username == USERNAME and password_hash == PASSWORD_HASH:
        print("Login successful")
        break

    attempts += 1
    print("Invalid username or password.")

if attempts == MAX_ATTEMPTS:
    print("Too many failed attempts. Access blocked.")
