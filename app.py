from flask import Flask, request, send_file, jsonify

app = Flask(__name__)

movies = [
    {
        "title": "Inception",
        "director": "Christopher Nolan",
        "year": 2010,
        "watched": True,
        "id": 1,
    },
    {
        "title": "The Matrix",
        "director": "The Wachowskis",
        "year": 1999,
        "watched": True,
        "id": 2,
    },
    {
        "title": "Interstellar",
        "director": "Christopher Nolan",
        "year": 2014,
        "watched": False,
        "id": 3,
    },
    {
        "title": "The Godfather",
        "director": "Francis Ford Coppola",
        "year": 1972,
        "watched": True,
        "id": 4,
    },
]

@app.route("/movies", methods=["GET"])
def get_movies():
    director = request.args.get("director")
    if director:
        filtered_movies = [m for m in movies if m["director"] == director]
    else:
        filtered_movies = movies
    return jsonify(filtered_movies)

@app.route("/movies/<int:id>", methods=["GET"])
def get_movie(id):
    movie = next((m for m in movies if m["id"] == id), None)
    if movie:
        return jsonify(movie)
    return jsonify({"error": "Movie not found"}), 404

@app.route("/")
def home():
    return send_file("index.html")

@app.route("/movies", methods=["POST"])
def debug_body():
    data = request.get_json()   # read JSON request body
    new_movie = {
        "title": data.get("title"),
        "director": data.get("director"),
        "year": data.get("year"),
        "watched": data.get("watched"),
        "id": max(m["id"] for m in movies) + 1 if movies else 1
    }

    movies.append(new_movie)
    return jsonify(new_movie), 201

if __name__ == "__main__":
    app.run(debug=True)