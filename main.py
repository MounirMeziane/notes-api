from fastapi import FastAPI
from fastapi import HTTPException
from pydantic import BaseModel, Field


app = FastAPI()

notes = [
    {"id": 1, "title": "dogs", "content": "pictures of dogs"},
    {"id": 2, "title": "cats",  "content": "pictures of cats"},
    {"id": 3, "title": "mouses",  "content": "pictures of mouses"},
]


class NewNote(BaseModel):
    # the smallest is 2 letters
    title: str = Field(min_length=2, max_length=25)
    content: str = Field(min_length=2, max_length=150)


@app.post("/notes", status_code=201)
def create_note(new_note: NewNote):
    id_new = 0
    for note in notes:
        if note["id"] > id_new:
            id_new = note["id"]
    id_new = id_new + 1
    note = {"id": id_new, "title": new_note.title, "content": new_note.content}
    notes.append(note)
    return note


@app.delete("/notes/{note_id}")
def delete_note(note_id: int):
    for note in notes:
        if note["id"] == note_id:
            notes.remove(note)
            return {"message": "note deleted"}
    raise HTTPException(
        status_code=404, detail="we dont have that note"
    )


@app.get("/notes/{notes_id}")
# you write id number and gives title and content of that ID
def selected_note(notes_id: int):

    for note in notes:
        if note["id"] == notes_id:
            return note
    raise HTTPException(
        status_code=404, detail="we dont have that note")


@app.get("/notes")
def reading():
    return notes


@app.get("/")
def show_answer():
    return {"page": "welcome to my page "}
