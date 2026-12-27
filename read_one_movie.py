import sqlite3

with sqlite3.connect("movies.db") as connection:
    connection.row_factory = sqlite3.Row
    
    cursor = connection.execute("""
        SELECT
        movies.id,
        movies.title,
        movies.year,
        directors.name AS director_name
        FROM movies
        JOIN directors
          ON movies.director_id = directors.id
        WHERE movies.id = 5
    """)
    
    one_movie = cursor.fetchone()

    if one_movie is None:
        print("No movie found")
    else:
        print(dict(one_movie))
