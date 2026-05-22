# Caesar Cipher Program

# Function to encrypt message
def encrypt(message, shift):
    encrypted_message = ""

    for char in message:
        if char.isalpha():  # Check if character is a letter
            # Convert to uppercase for consistency
            ascii_start = ord('A') if char.isupper() else ord('a')

            # Shift character
            new_char = chr((ord(char) - ascii_start + shift) % 26 + ascii_start)

            encrypted_message += new_char
        else:
            # Preserve spaces and symbols
            encrypted_message += char

    return encrypted_message


# Function to decrypt message
def decrypt(message, shift):
    return encrypt(message, -shift)


# Main program
print("=== Caesar Cipher Program ===")

while True:
    print("\n1. Encrypt")
    print("2. Decrypt")
    print("3. Exit")

    choice = input("Choose an option (1/2/3): ")

    if choice == "1":
        message = input("Enter message: ")
        shift = int(input("Enter shift value: "))

        encrypted = encrypt(message, shift)

        print("Encrypted message:", encrypted)

    elif choice == "2":
        message = input("Enter encrypted message: ")
        shift = int(input("Enter shift value: "))

        decrypted = decrypt(message, shift)

        print("Decrypted message:", decrypted)

    elif choice == "3":
        print("Goodbye!")
        break

    else:
        print("Invalid option! Please choose 1, 2, or 3.")