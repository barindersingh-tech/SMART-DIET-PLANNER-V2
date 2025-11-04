import sqlite3

conn = sqlite3.connect("diet.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS diet_plans (
    plan_id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    meal_type TEXT,
    meal TEXT,
    calories INTEGER,
    plan_date TEXT DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id)
)
""")

conn.commit()
conn.close()

print("✅ diet_plans table created successfully!")
