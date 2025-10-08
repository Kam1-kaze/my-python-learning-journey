import random
import string

def generate_cipher_mapping():
    chars = " " + string.punctuation + string.ascii_letters + string.digits
    chars = list(chars)
    keys = chars.copy()
    random.shuffle(keys)
    return chars, keys

def main():
    chars, keys = generate_cipher_mapping()

    #ENCRYPT
    def encrypt():
        plain_text = input("ENTER AN ENCRYPTED MESSAGE: ")
        cipher_text = ""
        for letters in plain_text:
            index = chars.index(letters)
            cipher_text += keys[index]
        #plain = input("Message to encrypt: ")
        #cipher = "".join(keys[chars.index(c)] for c in plain)
        #print("Encrypted:", cipher)

        print(f"Original Message: {plain_text}")
        print(f"Encrypted Message: {cipher_text}")


    #DECRYPT
    def decrypt():
        cipher_text = input("ENTER AN ENCRYPTED MESSAGE: ")
        plain_text = ""
        for letters in cipher_text:
            index = keys.index(letters)
            plain_text += chars[index]
        #cipher = input("Message to decrypt: ")
        #plain = "".join(chars[keys.index(c)] for c in cipher)
        #print("Decrypted:", plain)

        print(f"Encrypted Message: {cipher_text}")
        print(f"Original Message: {plain_text}")

    while True:
        print("\n--- Cipher Menu ---")
        print("1. Encrypt a message")
        print("2. Decrypt a message")
        print("3. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            encrypt()
        elif choice == "2":
            decrypt()
        elif choice == "3":
            print("Exiting...")
            break
        else:
            print("Invalid option. Try again.")

if __name__ == "__main__":
    main()