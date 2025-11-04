import sqlite3
import pandas as pd

# Read your CSV file
df = pd.read_csv("diet_data.csv")

# Create (or connect to) the database
conn = sqlite3.connect("diet.db")

# Store the CSV into an SQL table
df.to_sql("diet_data", conn, if_exists="replace", index=False)

conn.close()

print("✅ Diet data imported successfully!")
