# Notes API

A REST API for saving school notes and linking each one to a course. Built with Python, FastAPI and SQLite.

## Features

- Create, read, update and delete notes
- Link each note to a subject (for example `CSI 2510`) with a foreign key
- Show the subject name next to each note using a SQL `LEFT JOIN`
- Validate input and return clear status codes
- Create the database tables automatically on startup

## How to run it

You need Python 3 installed.

```bash
git clone https://github.com/MounirMeziane/notes-api.git
cd notes-api
python -m venv .venv
```

Activate the virtual environment:

```bash
# Windows
.venv\Scripts\activate

# Mac / Linux
source .venv/bin/activate
```

Install the packages and start the server:

```bash
pip install fastapi uvicorn
uvicorn main:app --reload
```

Then open http://127.0.0.1:8000/docs to try every endpoint in the browser.

The database starts empty, so create a subject first, then use its `id` as the `subject_id` of your note.

## Endpoints

| Method | Path          | What it does                           | Success | Errors        |
| ------ | ------------- | -------------------------------------- | ------- | ------------- |
| POST   | `/subjects`   | Create a subject                       | 201     | 422           |
| POST   | `/notes`      | Create a note                          | 201     | 400, 422      |
| GET    | `/notes`      | List all notes with their subject name | 200     |               |
| GET    | `/notes/{id}` | Get one note                           | 200     | 404, 422      |
| PUT    | `/notes/{id}` | Update a note                          | 200     | 400, 404, 422 |
| DELETE | `/notes/{id}` | Delete a note                          | 200     | 404, 422      |

- **400**: the `subject_id` doesn't exist
- **404**: the note doesn't exist
- **422**: the input is invalid (for example, a title that is too short)

### Example

`POST /subjects`

```json
{ "name": "CSI 2510" }
```

`POST /notes`

```json
{
  "title": "Heaps",
  "content": "A min-heap keeps the smallest value at the root",
  "subject_id": 1
}
```

`GET /notes`

```json
[
  {
    "id": 1,
    "title": "Heaps",
    "content": "A min-heap keeps the smallest value at the root",
    "subject": "CSI 2510"
  }
]
```

## Database

One subject can have many notes. Each note points to one subject through `subject_id`.

```
subjects                 notes
+------+---------+       +------------+---------+
| id   | INTEGER | <--+  | id         | INTEGER |
| name | TEXT    |    |  | title      | TEXT    |
+------+---------+    |  | content    | TEXT    |
                      +--| subject_id | INTEGER |
                         +------------+---------+
```

## Project structure

- `main.py`: the routes and input validation
- `database.py`: the database connection and table creation