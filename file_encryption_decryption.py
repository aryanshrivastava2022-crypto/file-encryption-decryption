from cryptography.fernet import Fernet

# Generate a key (Run once and save it)
key = Fernet.generate_key()

# Save the key
with open("secret.key", "wb") as key_file:
    key_file.write(key)

# Load the key
with open("secret.key", "rb") as key_file:
    key = key_file.read()

cipher = Fernet(key)

print("🔐 File Encryption & Decryption Tool")

choice = input("Choose (E)ncrypt or (D)ecrypt: ").upper()

filename = input("Enter file name: ")

try:
    with open(filename, "rb") as file:
        data = file.read()

    if choice == "E":
        encrypted = cipher.encrypt(data)
        with open("encrypted_" + filename, "wb") as file:
            file.write(encrypted)
        print("✅ File encrypted successfully!")

    elif choice == "D":
        decrypted = cipher.decrypt(data)
        with open("decrypted_" + filename, "wb") as file:
            file.write(decrypted)
        print("✅ File decrypted successfully!")

    else:
        print("❌ Invalid choice.")

except FileNotFoundError:
    print("❌ File not found.")
except Exception as e:
    print("Error:", e)
