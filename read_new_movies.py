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
          WHERE movies.year > 2000
    """)

    for row in cursor:
        movie_dict = dict(row)
        print(movie_dict)