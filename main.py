from fastapi import FastAPI
from fastapi import HTTPException


app = FastAPI()

notes = [
    {"id": 1, "title": "dogs", "content": "pictures of dogs"},
    {"id": 2, "title": "cats",  "content": "pictures of cats"},
    {"id": 3, "title": "mouses",  "content": "pictures of mouses"},
]


@app.get("/notes/{notes_id}")
# you write id number and gives title and content of that ID
def reading(notes_id: int):

    for note in notes:
        if note["id"] == notes_id:
            return note
    raise HTTPException(
        status_code=404, detail="we dont have that many notes")


@app.get("/")
def show_answer():
    return {"page": "welcome to my page "}
