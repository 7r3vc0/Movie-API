# Movies API

A simple RESTful API built with Flask that manages a list of movies in memory.

## Features

- `GET /movies` – returns all movies as JSON
- `GET /movies/<id>` – returns a single movie by ID (if you implemented this)
- `POST /movies` – creates a new movie from JSON:
  - Server assigns the `id`
  - Returns the created movie
  - Uses HTTP status `201 Created`

Movies have this shape:

```json
{
  "id": 1,
  "title": "Inception",
  "director": "Christopher Nolan",
  "year": 2010,
  "watched": true
}