import sqlite3

# Connect to your existing database
conn = sqlite3.connect("diet.db")
cursor = conn.cursor()

# Create users table
cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL,
    account_type TEXT NOT NULL,
    payment_method TEXT,
    veg_type TEXT,
    allergies TEXT,
    medical_conditions TEXT
);
""")

conn.commit()
conn.close()
print("✅ Users table created successfully in diet.db")
