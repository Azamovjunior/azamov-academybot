import sqlite3

conn = sqlite3.connect("db.sqlite3")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS users(
    user_id INTEGER,
    name TEXT,
    age TEXT,
    phone TEXT,
    status TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS chats(
    admin_id INTEGER,
    user_id INTEGER
)
""")

conn.commit()

def add_user(user_id, name, age, phone):
    cursor.execute("INSERT INTO users VALUES (?, ?, ?, ?, ?)",
                   (user_id, name, age, phone, "pending"))
    conn.commit()

def approve_user(user_id):
    cursor.execute("UPDATE users SET status='approved' WHERE user_id=?", (user_id,))
    conn.commit()

def set_chat(admin_id, user_id):
    cursor.execute("DELETE FROM chats")
    cursor.execute("INSERT INTO chats VALUES (?, ?)", (admin_id, user_id))
    conn.commit()

def get_chat():
    cursor.execute("SELECT * FROM chats")
    return cursor.fetchone()
