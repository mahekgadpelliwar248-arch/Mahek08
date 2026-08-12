from fastapi import FastAPI

app = FastAPI()

movies = []


@app.get("/")
def home():
    return {"message": "Movie Management API is working!"}


@app.get("/movies")
def get_movies():
    return movies