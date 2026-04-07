# utils/auth.py

def login(username: str, password: str) -> bool:
    # Replace with real DB lookup later
    valid_users = {
        "admin": "surf123",
        "user": "wave456"
    }
    return valid_users.get(username) == password