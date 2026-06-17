import json
import os
from cryptography.fernet import Fernet

KEY_FILE = "secret.key"
DATA_FILE = "password.json"

# Generate key if not exists
def generate_key():
    if not os.path.exists(KEY_FILE):
        key = Fernet.generate_key()
        with open(KEY_FILE, "wb") as file:
            file.write(key)

# load encryption key
def load_key():
    with open(KEY_FILE, "rb") as file:
        return file.read()
    
generate_key()

fernet = Fernet(load_key())

MASTER_PASSWORD = "admin 123"

master = input("Enter Master Password: ")

if master != MASTER_PASSWORD:
    print("Access Denied!")
    exit()

def load_passwords():
    try:
        with open(DATA_FILE, "r") as file:
            return json.load(file)
    except:
        return {}
def save_password(data):
    with open(DATA_FILE, "w") as file:
        json.dump(data, file, indent=4)

while True:
    print("\n===== Password Manager =====")
    print("1. Add Password")
    print("2. View Passwords")
    print("3. Search Password")
    print("4. Delete Password")
    print("5.Exit")

    choice = input("Enter choice: ")

    passwords = load_passwords()

    if choice == "1":

        website = input("Website: ")
        username = input("Username: ")
        password = input("password: ")

        encrypted_password = fernet.encrypt(password.encode()).decode()

        passwords[website] = {
            "username": username,
            "password": encrypted_password
        }

        save_password (passwords)

        print("Password Stored Securely!")

    elif choice == "2":

        if not passwords:
            print("No password stored. ")
        else:
            for website, details in passwords.items():

                decrypted_password = fernet.decrypt(
                    details["password"].encode()
                ).decode()

                print(f"\nWebsite: {website}")
                print(f"Username: {details["username"]}")
                print(f"Password: {decrypted_password}")

    elif choice == "3":

        website = input("Website: ")

        if website in passwords:

            decrypted_password = fernet.decrypt(passwords[website]["password"].encode()).decode()
            print("Username:" , passwords[website]["username"])
            print("Password:", decrypted_password)

        else:
            print("Website not found.")
        
    elif choice == "4":

        website = input("website: ")

        if website in passwords:
            del passwords[website]
            save_passwords(passwords)
            print("password Deleted.")
        else:
            print("Website not found.")

    elif choice == "5":
        print("Goodbye!")
        break

    else:
        print("Invalid choice.")
            



    