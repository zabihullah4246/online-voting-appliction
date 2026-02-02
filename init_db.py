import sqlite3
import os
import bcrypt

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "database.db")

# Delete existing database to start fresh
if os.path.exists(DB_PATH):
    os.remove(DB_PATH)

db = sqlite3.connect(DB_PATH)
cursor = db.cursor()

cursor.execute("""
CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL,
    role TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
""")

cursor.execute("""
CREATE TABLE candidates (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT UNIQUE NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
""")

cursor.execute("""
CREATE TABLE votes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id TEXT NOT NULL,
    candidate TEXT NOT NULL,
    voted_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    ip_address TEXT,
    user_agent TEXT,
    UNIQUE(student_id),
    FOREIGN KEY (student_id) REFERENCES users(student_id)
)
""")

cursor.execute("""
CREATE TABLE settings (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    voting_open INTEGER DEFAULT 1,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
""")

# Hash passwords
admin_password = bcrypt.hashpw(b"admin123", bcrypt.gensalt()).decode('utf-8')

# Insert Admin
cursor.execute(
    "INSERT INTO users (student_id, password, role) VALUES (?,?,?)",
    ("admin", admin_password, "admin")
)

# Insert Candidates
cursor.execute("INSERT INTO candidates (name) VALUES ('Candidate A')")
cursor.execute("INSERT INTO candidates (name) VALUES ('Candidate B')")

# Insert Settings
cursor.execute("INSERT INTO settings (voting_open) VALUES (1)")

db.commit()
db.close()

print("Database created successfully!")
print("Admin credentials: student_id='admin', password='admin123'")
