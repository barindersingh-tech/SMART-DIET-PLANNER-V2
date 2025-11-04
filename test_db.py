import sqlite3
conn = sqlite3.connect("diet.db")
cursor = conn.cursor()
cursor.execute("SELECT * FROM diet_data LIMIT 5;")
for row in cursor.fetchall():
    print(row)
conn.close()
