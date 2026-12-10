# Movie API

A simple RESTful API built with **Python** and **Flask** that manages an in-memory list of movies, plus a small HTML front-end to create and view movies.

Built as a learning project to practice core REST concepts you’d use in real backends (including game backends): JSON request/response, server-side IDs, and proper HTTP status codes.

---

## Tech stack

- Python
- Flask
- HTML / CSS / vanilla JavaScript
- In-memory data store (no database yet)

---

## Features

- `GET /movies` – return all movies as JSON
- `POST /movies` – create a new movie:
  - Reads JSON from the request body
  - Server assigns the `id`
  - Returns the created movie object
  - Uses HTTP status **`201 Created`**

Movie objects have this shape:

```json
{
  "id": 1,
  "title": "Inception",
  "director": "Christopher Nolan",
  "year": 2010,
  "watched": true
}