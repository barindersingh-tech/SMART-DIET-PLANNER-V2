import sqlite3

conn = sqlite3.connect("diet.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT NOT NULL,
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
print("✅ users table created successfully with all columns (veg_type, allergies, medical_conditions, etc.)!")
