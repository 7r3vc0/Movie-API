import sqlite3

conn = sqlite3.connect("movies.db")
cur = conn.cursor()

title = "' OR '1'='1"  # change this to any real title in your DB

query = f"SELECT * FROM movies WHERE title = '{title}';"
print("QUERY:", query)

rows = cur.execute(query).fetchall()
print("RESULT ROWS:", rows)

conn.close()