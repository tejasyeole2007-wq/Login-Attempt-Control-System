
# Login Attempt Control System

## Project Overview
A Python-based Login Attempt Control System that protects user accounts by locking them temporarily after repeated incorrect password attempts.

## Technologies Used
- Python
- hashlib
- hmac
- secrets
- JSON
- datetime

## Features
- Secure password storage using salted password hashes.
- PBKDF2HMAC with SHA-256.
- Random 16-byte salt for every user.
- Password verification using hmac.compare_digest.
- Account locks after 3 incorrect password attempts.
- Account lock duration of 5 minutes.
- Failed attempt counter resets after successful login.
- Same error message for unknown usernames and incorrect passwords.
- Login attempts logged with date, time, username, and status.

## Installation
Python 3 is required.

No external libraries are required because the project uses Python's built-in modules.

## How to Run

Open the terminal and execute:

```bash
python login_system.py
```

## How to Use

1. Select option 1 to register a new user.
2. Enter a username and password.
3. Select option 2 to log in.
4. Enter your registered username and password.
5. After 3 incorrect attempts, the account is locked for 5 minutes.
6. After the lock expires, log in using the correct password.

## Testing Results

1. User registration: Successful.
2. Incorrect password attempts: Tested.
3. Three incorrect attempts account lock: Successful.
4. Correct password during lock: Rejected.
5. Correct password after lock expiry: Successful.
6. Login attempt logging: Successful.

## Security
- Passwords are never stored in plain text.
- Random salts are used for password hashing.
- PBKDF2HMAC uses SHA-256 with 600,000 iterations.
- Password hashes are compared using hmac.compare_digest.
- Unknown usernames and incorrect passwords show the same error message.
- Account lock duration is 5 minutes.

## Project Files

- login_system.py - Main login system program.
- users.json - Stores usernames, salts, and password hashes locally.
- login_attempts.log - Stores login attempt records locally.

Note: users.json and login_attempts.log are private local files and should not be uploaded to GitHub.

## Conclusion
The Login Attempt Control System successfully demonstrates secure password storage, login attempt monitoring, account locking, and password verification.
