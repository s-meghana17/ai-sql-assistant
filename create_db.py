import sqlite3

conn = sqlite3.connect("company.db")
cursor = conn.cursor()

# Customers table
cursor.execute("""
CREATE TABLE IF NOT EXISTS customers (
    id INTEGER PRIMARY KEY,
    name TEXT,
    email TEXT
)
""")

# Orders table
cursor.execute("""
CREATE TABLE IF NOT EXISTS orders (
    id INTEGER PRIMARY KEY,
    customer_id INTEGER,
    amount REAL,
    date TEXT
)
""")

# Insert sample data
cursor.execute("INSERT INTO customers (name,email) VALUES ('Alice','alice@gmail.com')")
cursor.execute("INSERT INTO customers (name,email) VALUES ('Bob','bob@gmail.com')")

cursor.execute("INSERT INTO orders (customer_id,amount,date) VALUES (1,250,'2026-01-10')")
cursor.execute("INSERT INTO orders (customer_id,amount,date) VALUES (2,400,'2026-01-11')")

conn.commit()
conn.close()

print("Database created successfully!")
