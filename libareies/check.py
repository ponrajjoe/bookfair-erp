import sqlite3

conn = sqlite3.connect("book_fair.db")
cur = conn.cursor()

cur.execute("SELECT * FROM books")
print(cur.fetchall())

conn.close()