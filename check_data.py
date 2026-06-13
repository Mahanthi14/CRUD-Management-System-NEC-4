import sqlite3

conn = sqlite3.connect("database.db")
cursor = conn.cursor()

cursor.execute("SELECT * FROM people")
rows = cursor.fetchall()

print("People Table Data:")
for row in rows:
    print(row)

conn.close()