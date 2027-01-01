from fastapi.testclient import TestClient
from main import app
import database
database.DATABASE_NAME = "tests_notes.db"


client = TestClient(app)


def test_create_note():
    subject = client.post("/subjects", json={"name": "CSI2510"})
    subject_id = subject.json()["id"]
    response = client.post("/notes", json={
        "title": "Mounir", "content": "Pics of mounir", "subject_id": subject_id})
    assert response.status_code == 201
    assert response.json()["title"] == "Mounir"


def test_reading():
    subject = client.post("/subjects", json={"name": "CSI2510"})
    subject_id = subject.json()["id"]
    note = client.post("/notes", json={
        "title": "Mounir", "content": "Pics of mounir", "subject_id": subject_id})
    note_id = note.json()["id"]
    response = client.get(f"/notes/{note_id}")
    assert response.status_code == 200
    assert response.json()["title"] == "Mounir"
    assert response.json()["subject_id"] == subject_id


def test_read_missing_note():
    response = client.get("/notes/-1")
    assert response.status_code == 404


def test_reject_blank_title():
    subject = client.post("/subjects", json={"name": "CSI2510"})
    subject_id = subject.json()["id"]
    response = client.post("/notes", json={
        "title": "    ", "content": "Pics of mounir", "subject_id": subject_id})
    assert response.status_code == 422


def test_delete_note():
    subject = client.post("/subjects", json={"name": "CSI2510"})
    subject_id = subject.json()["id"]
    note = client.post("/notes", json={
        "title": "Mounir", "content": "Pics of mounir", "subject_id": subject_id})
    note_id = note.json()["id"]
    response = client.delete(f"/notes/{note_id}")
    assert response.status_code == 200
    response = client.get(f"/notes/{note_id}")
    assert response.status_code == 404
