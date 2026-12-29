
import hashlib
import hmac
import secrets
import time
import json
import os
from datetime import datetime

USERS_FILE = "users.json"
LOG_FILE = "login_attempts.log"

MAX_ATTEMPTS = 3
LOCK_TIME = 300  # 5 minutes
ITERATIONS = 600000


def hash_password(password, salt):
    return hashlib.pbkdf2_hmac(
        "sha256",
        password.encode(),
        salt,
        ITERATIONS
    )


def load_users():
    if os.path.exists(USERS_FILE):
        with open(USERS_FILE, "r") as file:
            return json.load(file)
    return {}


def save_users(users):
    with open(USERS_FILE, "w") as file:
        json.dump(users, file, indent=4)


def log_attempt(username, success):
    with open(LOG_FILE, "a") as file:
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        status = "SUCCESS" if success else "FAILURE"
        file.write(f"{timestamp} | {username} | {status}\n")


def register_user(username, password):
    users = load_users()

    if username in users:
        print("Username already exists.")
        return

    salt = secrets.token_bytes(16)
    password_hash = hash_password(password, salt)

    users[username] = {
        "salt": salt.hex(),
        "password_hash": password_hash.hex(),
        "attempts": 0,
        "lock_until": 0
    }

    save_users(users)
    print("Registration successful!")


def login(username, password):
    users = load_users()
    user = users.get(username)

    # Generic failure for unknown usernames
    # A dummy hash helps avoid an obvious timing difference.
    if user is None:
        dummy_salt = bytes(16)
        hash_password(password, dummy_salt)
        log_attempt(username, False)
        print("Invalid username or password.")
        return

    current_time = time.time()
    lock_until = user.get("lock_until", 0)

    if current_time < lock_until:
        remaining = int(lock_until - current_time + 0.999)
        minutes, seconds = divmod(remaining, 60)
        print(f"Account locked. Try again in {minutes}m {seconds}s.")
        log_attempt(username, False)
        return

    salt = bytes.fromhex(user["salt"])
    entered_hash = hash_password(password, salt)
    stored_hash = bytes.fromhex(user["password_hash"])

    if hmac.compare_digest(entered_hash, stored_hash):
        user["attempts"] = 0
        user["lock_until"] = 0
        save_users(users)
        log_attempt(username, True)
        print("Login successful! Welcome.")
    else:
        user["attempts"] += 1

        if user["attempts"] >= MAX_ATTEMPTS:
            user["attempts"] = 0
            user["lock_until"] = current_time + LOCK_TIME
            save_users(users)
            log_attempt(username, False)
            print("Invalid username or password.")
            print("Account locked for 5 minutes.")
        else:
            save_users(users)
            log_attempt(username, False)
            remaining = MAX_ATTEMPTS - user["attempts"]
            print("Invalid username or password.")
            print(f"Attempts remaining: {remaining}")


def main():
    while True:
        print("\n===== LOGIN ATTEMPT CONTROL SYSTEM =====")
        print("1. Register")
        print("2. Login")
        print("3. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            username = input("Create username: ").strip()
            password = input("Create password: ")
            if username and password:
                register_user(username, password)
            else:
                print("Username and password cannot be empty.")

        elif choice == "2":
            username = input("Username: ").strip()
            password = input("Password: ")
            login(username, password)

        elif choice == "3":
            print("Exiting program.")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
