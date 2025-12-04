def caesar_cipher(text, shift, mode):
    result = ""
    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            if mode == "encrypt":
                result += chr((ord(char) - base + shift) % 26 + base)
            elif mode == "decrypt":
                result += chr((ord(char) - base - shift) % 26 + base)
        else:
            result += char
    return result

while True:
    print("\nChoose an option:")
    print("1. Encrypt a message")
    print("2. Decrypt a message")
    print("3. Exit")
    choice = input("Enter your choice (1/2/3): ")

    if choice == "1":
        message = input("Enter message to encrypt: ")
        shift = int(input("Enter shift value: "))
        encrypted = caesar_cipher(message, shift, "encrypt")
        print("Encrypted message:", encrypted)

        # Decrypt back
        decrypted = caesar_cipher(encrypted, shift, "decrypt")
        print("Decrypted back:", decrypted)

    elif choice == "2":
        message = input("Enter message to decrypt: ")
        shift = int(input("Enter shift value: "))
        decrypted = caesar_cipher(message, shift, "decrypt")
        print("Decrypted message:", decrypted)
        re_encrypted = caesar_cipher(decrypted, shift, "encrypt")
        print("Re-encrypted message:", re_encrypted)

    elif choice == "3":
        print("Exiting program.")
        break
    else:
        print("Invalid choice. Please try again.")