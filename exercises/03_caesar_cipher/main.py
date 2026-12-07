
# Caesar Cipher


def encrypt(plain_text, key):
    """Encrypt a string using Caesar cipher."""

    encrypted_text = ""

    # Reduce the key to a value between 0 and 25
    key = key % 26

    for char in plain_text:

        if "A" <= char <= "Z":
            new_char = chr(
                (ord(char) - ord("A") + key) % 26 + ord("A")
            )

        elif "a" <= char <= "z":
            new_char = chr(
                (ord(char) - ord("a") + key) % 26 + ord("a")
            )

        else:
            new_char = char

        encrypted_text += new_char

    return encrypted_text


def decrypt(cipher_text, key):
    """Decrypt a Caesar cipher string."""

    return encrypt(cipher_text, -key)


def main():

    print("Caesar Cipher")
    print("--------------------")

    choice = input(
        "1. Encrypt\n2. Decrypt\nChoose: "
    )

    text = input("Enter your text: ")

    try:
        key = int(input("Enter the key: "))

    except ValueError:
        print("The key must be an integer.")
        return

    if choice == "1":

        result = encrypt(text, key)
        print("Encrypted text:", result)

    elif choice == "2":

        result = decrypt(text, key)
        print("Decrypted text:", result)

    else:
        print("Invalid choice.")


if __name__ == "__main__":
    main()
