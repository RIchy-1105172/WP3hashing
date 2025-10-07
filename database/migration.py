import sqlite3

conn = sqlite3.connect("database.db")
cur = conn.cursor()
cur.execute("ALTER TABLE users ADD COLUMN password_hash TEXT;")
conn.commit()
conn.close()
print("passwordhash kolom toegevoegd")
