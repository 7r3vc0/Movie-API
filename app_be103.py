import sqlite3
from flask import Flask, g, jsonify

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

if __name__ == "__main__":
    app.run(debug=True, port=5001)