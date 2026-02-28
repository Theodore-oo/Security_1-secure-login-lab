import sqlite3
import hashlib
import scrypt
import salt

def hash_password(password):
        # return scrypt.hash(password, salt, N=16384, r=8, p=1)
    return hashlib.sha256(password.encode()).hexdigest()

conn = sqlite3.connect('users_2.db')
cursor = conn.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE,
    password TEXT
)
''')

def register(username, password):
    hashed = hash_password(password)
    cursor.execute("INSERT INTO users (username, password) VALUES (?, ?)", (username, hashed))
    conn.commit()

def login(username, password):
    hashed = hash_password(password)
#     cursor.execute("SELECT * FROM users WHERE username=? AND password=?", (username, hashed))
    cursor.execute(f"SELECT * FROM users WHERE username='{username}' AND password='{hashed}'")
    return cursor.fetchone()

# Test
register("admin", "123456")
user = login("admin", "123456")
# user = login("admin' --", "anything")

if user:
    print("Login Success")
else:
    print("Login Failed")