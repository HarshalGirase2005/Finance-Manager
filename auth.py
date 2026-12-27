import hashlib
from database import get_connection

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def register(username, password):
    with get_connection() as conn:
        try:
            conn.execute("INSERT INTO users (username, password) VALUES (?, ?)", 
                         (username, hash_password(password)))
            conn.commit()
            print("Registered successfully.")
        except:
            print("Username already exists.")

def login(username, password):
    with get_connection() as conn:
        c = conn.cursor()
        c.execute("SELECT id FROM users WHERE username=? AND password=?", 
                  (username, hash_password(password)))
        user = c.fetchone()
        return user[0] if user else None
