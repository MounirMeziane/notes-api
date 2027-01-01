import sqlite3


def make_connection():
    connection = sqlite3.connect("notes.db")
    receiver = connection.cursor()
    receiver.execute("PRAGMA foreign_keys=ON")
    return connection


def make_tables():
    connection = make_connection()
    receiver = connection.cursor()

    receiver.execute(
        """CREATE TABLE IF NOT EXISTS subjects 
    (id INTEGER PRIMARY KEY, name TEXT NOT NULL)""")
    receiver.execute(
        """CREATE TABLE IF NOT EXISTS notes (
    id INTEGER PRIMARY KEY,
    title TEXT,
    content TEXT,
    subject_id INTEGER REFERENCES subjects(id));
    """)
    connection.commit()
    connection.close()
