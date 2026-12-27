# Notes API

A small API (Application Programming Interface) to create, view and delete notes.

## Example

**Input:** `POST /notes`
```json
{
  "title": "birds",
  "content": "pictures of birds"
}
```

**Output:** `201 Created`
```json
{
  "id": 4,
  "title": "birds",
  "content": "pictures of birds"
}
```

## Endpoints

| Method | Path                | What it does                               |
| ------ | ------------------- | ------------------------------------------ |
| GET    | `/notes`            | Shows all notes                            |
| GET    | `/notes/{notes_id}` | Shows one note, or 404 if it doesn't exist |
| POST   | `/notes`            | Adds a note, or 422 if the data is invalid |
| DELETE | `/notes/{note_id}`  | Deletes a note, or 404 if it doesn't exist |

## Built with

Python, FastAPI and Pydantic

## How to run (Windows)

1. Create and activate a virtual environment: `python -m venv .venv`, then `.venv\Scripts\activate`
2. Install the packages: `pip install -r requirements.txt`
3. Run `fastapi dev main.py`
4. Open `http://127.0.0.1:8000/docs` to test it

## What I learned

- Using a Pydantic class to reject bad data before my function runs
- Choosing the right status code: 200, 201, 404 or 422
- Using the biggest id + 1, because counting the notes created duplicate ids after a delete
- Notes kept in memory disappear when the server restarts

## What's next

- Save the notes in a SQL (Structured Query Language) database so they survive a restart