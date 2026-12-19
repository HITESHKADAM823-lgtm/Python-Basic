"""Encode or decode text with a Caesar cipher (learning project)."""
def shift_text(message, shift):
    output = []
    for char in message:
        if char.isalpha():
            base = ord("A") if char.isupper() else ord("a")
            output.append(chr((ord(char) - base + shift) % 26 + base))
        else:
            output.append(char)
    return "".join(output)

print("SECRET AGENT MESSAGE TOOL")
print("1. Encode   2. Decode")
choice = input("Choose 1 or 2: ").strip()
message = input("Enter your message: ")
try:
    key = int(input("Shift key (1-25): "))
except ValueError:
    print("Key must be a whole number.")
    raise SystemExit
if not 1 <= key <= 25:
    print("Choose a key from 1 to 25.")
elif choice == "1":
    print("Encoded:", shift_text(message, key))
elif choice == "2":
    print("Decoded:", shift_text(message, -key))
else:
    print("Invalid option.")

print("Note: Caesar cipher is for learning, not secure encryption.")
