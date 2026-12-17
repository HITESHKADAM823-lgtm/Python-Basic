"""Generate a random password using Python's secure secrets module."""
import secrets
import string

try:
    length = int(input("Password length (8–64): "))
except ValueError:
    print("Please enter a whole number.")
    raise SystemExit

if not 8 <= length <= 64:
    print("Choose a length from 8 to 64.")
    raise SystemExit

alphabet = string.ascii_letters + string.digits + "!@#$%^&*()-_=+"
password = "".join(secrets.choice(alphabet) for _ in range(length))
print("\nGenerated password:")
print(password)
print("Save it in a trusted password manager. Never share it.")
