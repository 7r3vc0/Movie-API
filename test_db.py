import sqlite3

# 1. Open a connection to the movies.db file in this folder
with sqlite3.connect("movies.db") as connection:
    cursor = connection.cursor()

    # 2. Run a SELECT query
    cursor.execute("""
        SELECT title, year, rating
        FROM movies
        ORDER BY year
        LIMIT 5;
    """)

    # 3. Fetch and print the rows
    rows = cursor.fetchall()
    for row in rows:
        title, year, rating = row
        print(f"{year}: {title} (rating {rating})")

# 4. When the 'with' block ends, the connection is closed automatically