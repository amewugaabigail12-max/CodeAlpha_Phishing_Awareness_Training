# Insecure Login Example
# This code is intentionally insecure for security review purposes.

username = input("Username: ")
password = input("Password: ")

if username == "admin" and password == "123456":
    print("Login successful")
else:
    print("Invalid username or password")
