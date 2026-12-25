from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def show_answer():
    return {"page": "welcome to my page "}
