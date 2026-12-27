import sqlite3

title = input("Movie title: ")

conn = sqlite3.connect("movies.db")

sql = f"SELECT title, year FROM movies Where title = ?"

for row in conn.execute(sql, (title,)):
    print(row)

conn.close()