import sqlite3

with sqlite3.connect("movies.db") as conn:
    # 1) parameterized INSERT
    conn.execute(
        "INSERT INTO movies (title, year, rating, director_id) VALUES (?, ?, ?, ?)",
        ("Test Movie 2", 2024, 5, 1),
    )
    conn.commit()

    # 2) parameterized SELECT to verify
    sql = "SELECT title, year, rating, director_id FROM movies WHERE title = ?"
    cursor = conn.execute(sql, ("Test Movie 2",))
    for row in cursor:
        print(row)