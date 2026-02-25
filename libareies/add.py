import sqlite3

conn = sqlite3.connect("book_fair.db")
cur = conn.cursor()

books = [
    ("Gitanjali", "Rabindranath Tagore", 1910, 1),
    ("Malgudi Days", "R.K. Narayan", 1943, 2),
    ("Train to Pakistan", "Khushwant Singh", 1956, 3),
    ("Godaan", "Munshi Premchand", 1936, 4),
    ("Swami", "Sharadindu Bandyopadhyay", 1937, 5),
    ("Untouchable", "Mulk Raj Anand", 1935, 6),
    ("Clear Light of Day", "Anita Desai", 1980, 7),
    ("The Room on the Roof", "Ruskin Bond", 1956, 8),
    ("Midnight’s Children", "Salman Rushdie", 1981, 9),
    ("The Guide", "R.K. Narayan", 1958, 10),
    ("Nectar in a Sieve", "Kamala Markandaya", 1954, 11),
    ("Agnisakshi", "Lalithambika Antharjanam", 1976, 12),
    ("Rajmohan’s Wife", "Bankim Chandra Chatterjee", 1864, 13),
    ("The Shadow Lines", "Amitav Ghosh", 1988, 14),
    ("Famine", "Liam O’Flaherty", 1937, 15)
]

cur.executemany("""
INSERT INTO books (book_name, author, year, stall_no)
VALUES (?, ?, ?, ?)
""", books)

conn.commit()
conn.close()

print("✅ Books inserted successfully")