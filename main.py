from fastapi import FastAPI
from fastapi import HTTPException
from pydantic import BaseModel, Field, ConfigDict
import sqlite3
from database import make_connection, make_tables


app = FastAPI()
make_tables()


class NewNote(BaseModel, str_strip_whitespace=True):
    # the smallest is 2 letters
    title: str = Field(min_length=2, max_length=25)
    content: str = Field(min_length=2, max_length=150)
    subject_id: int


class NewSubject(BaseModel, str_strip_whitespace=True):
    name: str = Field(min_length=7, max_length=8)


@app.post("/notes", status_code=201)
def create_note(new_note: NewNote):
    connection = make_connection()
    receiver = connection.cursor()
    try:
        receiver.execute(
            "INSERT INTO notes (title, content, subject_id) VALUES (?, ?, ?)", (new_note.title, new_note.content, new_note.subject_id))
    except sqlite3.IntegrityError:
        connection.close()
        raise HTTPException(status_code=400, detail="subject doesnt exist")
    connection.commit()
    connection.close()
    note = {"id": receiver.lastrowid,
            "title": new_note.title, "content": new_note.content, "subject_id": new_note.subject_id}
    return note


@app.delete("/notes/{note_id}")
def delete_note(note_id: int):
    connection = make_connection()
    receiver = connection.cursor()
    receiver.execute("DELETE FROM notes WHERE id = ?", (note_id,))
    connection.commit()
    connection.close()
    if (receiver.rowcount == 0):
        raise HTTPException(
            status_code=404, detail="we dont have that note")
    return {"message": "note deleted"}


@app.get("/notes/{notes_id}")
# you write id number and gives title and content of that ID
def selected_note(notes_id: int):
    connection = make_connection()
    receiver = connection.cursor()
    receiver.execute("SELECT * FROM notes WHERE id = ?", (notes_id,))
    row = receiver.fetchone()
    connection.close()
    if row is None:
        raise HTTPException(
            status_code=404, detail="we dont have that note")
    note = {"id": row[0], "title": row[1],
            "content": row[2], "subject_id": row[3]}
    return note


@app.get("/notes")
def reading():
    connection = make_connection()
    receiver = connection.cursor()
    receiver.execute("""SELECT notes.id, notes.title, notes.content, subjects.name, subjects.id FROM notes
                    LEFT JOIN subjects ON notes.subject_id = subjects.id""")
    rows = receiver.fetchall()
    connection.close()
    all_notes = []
    for row in rows:
        note = {"id": row[0], "title": row[1],
                "content": row[2], "subject": row[3], "subject_id": row[4]}
        all_notes.append(note)
    return all_notes


@app.put("/notes/{note_id}")
def change_note(note_id: int, new_note: NewNote):
    connection = make_connection()
    receiver = connection.cursor()
    try:
        receiver.execute("UPDATE notes SET title = ? , content = ?, subject_id=? WHERE id = ?",
                         (new_note.title, new_note.content, new_note.subject_id,  note_id))
    except sqlite3.IntegrityError:
        connection.close()
        raise HTTPException(status_code=400, detail="subject doesnt exist")
    connection.commit()
    connection.close()
    if (receiver.rowcount == 0):
        raise HTTPException(
            status_code=404, detail="we dont have that note")
    note = {"id": note_id,
            "title": new_note.title, "content": new_note.content, "subject_id": new_note.subject_id}
    return note


@app.post("/subjects",  status_code=201)
def create_subjects(new_subject: NewSubject):
    connection = make_connection()
    receiver = connection.cursor()
    receiver.execute(
        "INSERT INTO subjects (name) VALUES (?)", (new_subject.name,))
    connection.commit()
    connection.close()
    subject = {"id": receiver.lastrowid, "name": new_subject.name}
    return subject
