import sqlite3

conn = sqlite3.connect("book_fair.db")
cur = conn.cursor()

# -------------------------
# Books Table
# -------------------------
cur.execute("""
CREATE TABLE IF NOT EXISTS books (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    book_name TEXT NOT NULL,
    author TEXT NOT NULL,
    year INTEGER NOT NULL,
    stall_no INTEGER NOT NULL
)
""")

# -------------------------
# Requested Books Table
# -------------------------
cur.execute("""
CREATE TABLE IF NOT EXISTS requested_books (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    book_name TEXT NOT NULL,
    request_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
""")

conn.commit()
conn.close()

print("✅ Database created successfully")