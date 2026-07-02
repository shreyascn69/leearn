import sqlite3

# Connect to database
conn = sqlite3.connect('company.db')
cursor = conn.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS employees (
    id INTEGER PRIMARY KEY,
    name TEXT,
    salary REAL
)
""")

# Insert data
cursor.execute(
    "INSERT INTO employees (name, salary) VALUES (?, ?)",
    ("John", 50000)
)

# Save changes
conn.commit()

# Query data
cursor.execute("SELECT * FROM employees")
rows = cursor.fetchall()

for row in rows:
    print(row)

# Close connection
conn.close()