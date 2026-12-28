from itertools import count
import sqlite3
from turtle import title
from flask import Flask, g, jsonify
from flask import request

DATABASE = "movies.db"

app = Flask(__name__)

@app.get("/")
def hello():
    return jsonify({"message": "Movies API"})

@app.get("/debug-db")
def debug_db():
    db = get_db()
    return jsonify({"ok": True})

def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(DATABASE)
        g.db.row_factory = sqlite3.Row
    return g.db

@app.teardown_appcontext
def close_db(exception):
    db = g.pop("db", None)
    if db is not None:
        db.close()

@app.get("/movies/<int:movie_id>")
def get_movie(movie_id):
    db = get_db()
    row = db.execute(
        "SELECT * FROM movies WHERE id = ?",
          (movie_id,),
          ).fetchone()
    if row is None:
        return jsonify({"error": "Not found"}), 404 
    return jsonify(dict(row))

@app.get("/movies/<int:movies_id>/full")
def get_movie_full(movies_id):
    db = get_db()
    row = db.execute(
        "SELECT movies.id, movies.title, movies.year, movies.rating, directors.name AS director_name, directors.country AS director_country FROM movies JOIN directors on movies.director_id = directors.id WHERE movies.id = ?",
            (movies_id,),).fetchone()
    if row is None:
        return jsonify({"error": "Not found"}), 404 
    return jsonify(dict(row))

@app.get("/movies")
def list_movies():
    db = get_db()
    rows =db.execute("SELECT * FROM movies").fetchall()
    movies = [dict(row) for row in rows]
    return jsonify(movies)

@app.post("/movies")
def create_movie():
    data = request.get_json()

    # simple required-field check
    if not data or "title" not in data or "director_id" not in data:
        return jsonify({"error": "title and director_id are required"}), 400


    def get_db():
        if "db" not in g:
            g.db = sqlite3.connect(DATABASE)
            g.db.row_factory = sqlite3.Row
            g.db.execute("PRAGMA foreign_keys = ON")
        return g.db
   
    
    try:
        cursor = db.execute(
            "INSERT INTO movies (title, year, rating, director_id) VALUES (?, ?, ?, ?)",
            (data["title"], data.get("year"), data.get("rating"), data["director_id"]),
        )
        db.commit()
    except sqlite3.IntegrityError:
        return jsonify({"error": "Movie conflicts with an existing record or violates a constraint"}), 409
    except sqlite3.OperationalError:
        return jsonify({"error": "database operation failed"}), 500

    new_id = cursor.lastrowid

    created_movie = db.execute("SELECT id, title, year, rating, director_id FROM movies WHERE id = ?", (new_id,)).fetchone()
    return jsonify(dict(created_movie)), 201

@app.route("/movies/<int:movie_id>", methods=["PATCH"])
def update_movie(movie_id):
    data = request.get_json()
    db = get_db()

    fields = []
    params = []

    if "title" in data:
        fields.append("title = ?")
        params.append(data["title"])

    if "year" in data:
        fields.append("year = ?")
        params.append(data["year"])

    if "rating" in data:
        fields.append("rating = ?")
        params.append(data["rating"])

    if "director_id" in data:
        fields.append("director_id = ?")
        params.append(data["director_id"])

    if not fields:
        return jsonify({"error": "No fields to update"}), 400

    sql = f"UPDATE movies SET {', '.join(fields)} WHERE id = ?"
    params.append(movie_id)


    cursor = db.execute(sql, params)
    db.commit()
    
    if cursor.rowcount == 0:
        return jsonify({"error": "Not found"}), 404

    return jsonify({"ok": True}), 200

@app.route("/movies/<int:movie_id>", methods=["DELETE"])
def delete_movie(movie_id):
    db = get_db()
    cursor = db.execute("DELETE FROM movies WHERE id = ?", (movie_id,))
    db.commit()
    if cursor.rowcount == 0:
        return jsonify({"error": "Not found"}), 404
    return "", 204

import sqlite3

@app.get("/directors/<int:director_id>/movies")
def get_movies_by_director(director_id):
    db = get_db()
    director = db.execute(
        "SELECT 1 FROM movies WHERE director_id = ?",
        (director_id,)
    ).fetchone()
    
    if director is None:
        return jsonify({"error": "Not found"}), 404

    movies = db.execute("SELECT * FROM movies WHERE director_id = ?", (director_id,)).fetchall()
    return jsonify([dict(m) for m in movies]), 200

@app.get("/stats")
def stats():
    db = get_db()
    movie = db.execute("SELECT COUNT(*) As movie_count FROM movies").fetchone()[0]
    director = db.execute("SELECT COUNT(*) As director_count FROM directors").fetchone()[0]
    avg_rating = db.execute("SELECT AVG(rating) FROM movies").fetchone()[0]

    return jsonify({"movie_count": movie, "director_count": director, "avg_rating": avg_rating}), 200
    
@app.get("/debug-bad-sql")
def debug_bad_sql():
    db = get_db()
    try:
        db.execute("SELECT * FROM moviess")  # typo on purpose
    except sqlite3.OperationalError:
        # our bug → 500
        return jsonify({"error": "server database error"}), 500

    return jsonify({"ok": True})

if __name__ == "__main__":
    app.run(debug=True, port=5001)