import sqlite3

term = input("Search: ")

with sqlite3.connect("movies.db") as conn:
    cursor = conn.execute("SELECT * FROM movies WHERE title LIKE ?", (f"%{term}%",))
    for row in cursor:
        print(row)