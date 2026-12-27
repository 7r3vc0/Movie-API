import sqlite3

with sqlite3.connect("movies.db") as conn:
    conn.execute(
        "UPDATE movies SET rating = ? WHERE title = ?",
        (9.0, "Test Movie 2"),
    )
    conn.commit()

    sql = "SELECT title, rating FROM movies WHERE title =?"
    cursor = conn.execute(sql, ("Test Movie 2",))
    for row in cursor:
        print(row)
        