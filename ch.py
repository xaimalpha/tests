import sqlite3

conn = sqlite3.connect("finance.db")
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS expenses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    amount REAL,
    category TEXT,
    date TEXT
)
""")

cur.execute("INSERT INTO expenses (amount, category, date) VALUES (?, ?, ?)",
            (250, "food", "2026-12-11"))
conn.commit()

cur.execute("SELECT * FROM expenses")
print(cur.fetchall())

conn.close()