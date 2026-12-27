from flask import Flask, request, send_file, jsonify
from flasgger import Swagger
app = Flask(__name__)
app.config['SWAGGER'] = {
    'title': 'Movies API',
    'uiversion': 3
}



swagger_config = {
    "headers": [],
    "specs": [
        {
            "endpoint": "apispec_1",
            "route": "/apispec_1.json",
        }
    ],
    "static_url_path": "/flasgger_static",
    "swagger_ui": True,
    "specs_route": "/docs/"
}

swagger = Swagger(app, config=swagger_config)

movies = [
    {
        "title": "Inception",
        "director": "Christopher Nolan",
        "year": 2010,
        "watched": True,
        "id": 1,
        "genre": "Sci-Fi"
    },
    {
        "title": "The Matrix",
        "director": "The Wachowskis",
        "year": 1999,
        "watched": True,
        "id": 2,
        "genre": "Sci-Fi"
    },
    {
        "title": "Interstellar",
        "director": "Christopher Nolan",
        "year": 2014,
        "watched": False,
        "id": 3,
        "genre": "Sci-Fi"
    },
    {
        "title": "The Godfather",
        "director": "Francis Ford Coppola",
        "year": 1972,
        "watched": True,
        "id": 4,
        "genre": "Crime"
    },
]

@app.route("/")
def home():
    """
    Home route serving the index.html file
    ---
    tags:
      - Home
    responses:
      200:
        description: The home page
        schema:
          type: string
    """
    return send_file("index.html")

@app.route("/movies", methods=["GET"])
def get_movies():
    """
    Get all movies
    ---
    tags:
      - Movies
    parameters:
      - name: director
        in: query
        type: string
        required: false
        description: Filter movies by exact director name
    responses:
      200:
        description: A list of movies
        schema:
          type: array
          items:
            type: object
            properties:
              id:
                type: integer
              title:
                type: string
              director:
                type: string
              year:
                type: integer
              watched:
                type: boolean
    """
    director = request.args.get("director")
    if director:
        filtered_movies = [m for m in movies if m["director"] == director]
    else:
        filtered_movies = movies
    return jsonify(filtered_movies)

@app.route("/movies/<int:id>", methods=["GET"])
def get_movie(id):
    """
    Get a movie by ID
    ---
    tags:
      - Movies
    parameters:
      - name: id
        in: path
        type: integer
        required: true
        description: ID of the movie to retrieve
    responses:
      200:
        description: A single movie
        schema:
          type: object
          properties:
            id:
              type: integer
            title:
              type: string
            director:
              type: string
            year:
              type: integer
            watched:
              type: boolean
      404:
        description: Movie not found
        schema:
          type: object
          properties:
            error:
              type: string
            message:
              type: string
    """
    movie = next((m for m in movies if m["id"] == id), None)
    if movie:
        return jsonify(movie)
    return jsonify({"error": "not_found", "message": "Movie not found"}), 404

@app.route("/movies/<int:id>", methods=["PUT"])
def update_movie(id):
    """
    Update a movie by ID
    ---
    tags:
      - Movies
    parameters:
      - name: id
        in: path
        type: integer
        required: true
        description: ID of the movie to update
      - name: body
        in: body
        required: true
        schema:
          type: object
          properties:
            title:
              type: string
            director:
              type: string
            year:
              type: integer
            watched:
              type: boolean
            genre:
              type: string
    responses:
      200:
        description: The updated movie
        schema:
          type: object
          properties:
            id:
              type: integer
            title:
              type: string
            director:
              type: string
            year:
              type: integer
            watched:
            watched:
              type: boolean
            genre:
              type: string
      400:
        description: Validation error
        schema:
          type: object
          properties:
            error:
              type: string
            message:
              type: string
      404:
        description: Movie not found
        schema:
          type: object
          properties:
            error:
              type: string
            message:
              type: string      
    """
    data = request.get_json()
    
    # 1) Find the existing movie 
    movie = next((m for m in movies if m["id"] == id), None)
    if not movie:
        return jsonify({"error": "not_found", "message": "Movie not found"}), 404

    # 2) Validate input (same rules as POST)
    if not data.get("title"):
        return jsonify({
            "error": "validation_error",
            "message": "title is required"
        }), 400

    if not data.get("director"):
        return jsonify({
            "error": "validation_error",
            "message": "director is required"
        }), 400

    if "year" not in data:
        return jsonify({
            "error": "validation_error",
            "message": "year is required"
        }), 400

    if not isinstance(data.get("year"), int):
        return jsonify({
            "error": "validation_error",
            "message": "year must be a number"
        }), 400

    if "watched" not in data:
        return jsonify({
            "error": "validation_error",
            "message": "watched is required"
        }), 400

    if not isinstance(data.get("watched"), bool):
        return jsonify({
            "error": "validation_error",
            "message": "watched must be a boolean"
        }), 400

    if not data.get("genre"):
        return jsonify({
            "error": "validation_error",
            "message": "genre is required"
        }), 400

    if not isinstance(data.get("genre"), str):
        return jsonify({
            "error": "validation_error",
            "message": "genre must be a string"
        }), 400

    # 3) Replace the movie's representation (keep id the same)
    movie["title"] = data["title"]
    movie["director"] = data["director"]
    movie["year"] = data["year"]
    movie["watched"] = data["watched"]
    movie["genre"] = data["genre"]
    # movie["id"] stays unchanged

    return jsonify(movie), 200

@app.route("/movies/<int:id>", methods=["DELETE"])
def delete_movie(id):
    """
    Delete a movie by ID
    ---
    tags:
      - Movies
    parameters:
      - name: id
        in: path
        type: integer
        required: true
        description: ID of the movie to delete
    responses:
      204:
        description: Movie deleted successfully
      404:
        description: Movie not found
        schema:
          type: object
          properties:
            error:
              type: string
            message:
              type: string
    """
    global movies
    movie = next((m for m in movies if m["id"] == id), None)
    if not movie:
        return jsonify({"error": "not_found", "message": "Movie not found"}), 404
    movies = [m for m in movies if m["id"] != id]
    return  "", 204


@app.route("/movies", methods=["POST"])
def debug_body():
    """
    Debug route for creating a new movie
    ---
    tags:
      - Movies
    parameters:
      - name: body
        in: body
        required: true
        schema:
          type: object
          properties:
            title:
              type: string
            director:
              type: string
            year:
              type: integer
            watched:
              type: boolean
            genre:
              type: string
    responses:
      201:
        description: The created movie
        schema:
          type: object
          properties:
            id:
              type: integer
            title:
              type: string
            director:
              type: string
            year:
              type: integer
            watched:
              type: boolean
            genre:
              type: string
      400:
        description: Validation error
        schema:
          type: object
          properties:
            error:
              type: string
            message:
              type: string
    """
    data = request.get_json()

    # presence + basic type checks
    if not data.get("title"):
        return jsonify({
            "error": "validation_error",
            "message": "title is required"
        }), 400

    if not data.get("director"):
        return jsonify({
            "error": "validation_error",
            "message": "director is required"
        }), 400

    if "year" not in data:
        return jsonify({
            "error": "validation_error",
            "message": "year is required"
        }), 400

    if not isinstance(data.get("year"), int):
        return jsonify({
            "error": "validation_error",
            "message": "year must be a number"
        }), 400

    if "watched" not in data:
        return jsonify({
            "error": "validation_error",
            "message": "watched is required"
        }), 400

    if not isinstance(data.get("watched"), bool):
        return jsonify({
            "error": "validation_error",
            "message": "watched must be a boolean"
        }), 400

    if not data.get("genre"):
        return jsonify({
            "error": "validation_error",
            "message": "genre is required"
        }), 400
    
    if not isinstance(data.get("genre"), str):
        return jsonify({
            "error": "validation_error",
            "message": "genre must be a string"
        }), 400

    # only reach here if all validation passed ✅
    new_movie = {
        "title": data.get("title"),
        "director": data.get("director"),
        "year": data.get("year"),
        "watched": data.get("watched"),
        "genre": data.get("genre"),
        "id": max(m["id"] for m in movies) + 1 if movies else 1
    }

    movies.append(new_movie)
    return jsonify(new_movie), 201

if __name__ == "__main__":
    app.run(debug=True)