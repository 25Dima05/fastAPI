from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class FilmModel(BaseModel):
    id: int
    title: str
    likes: int
    dislikes: int
    publish_year: int
    genre: str

films = [
    {"id": 1, "title": "Inception", "likes": 120, "dislikes": 15, "publish_year": 2010, "genre": "Sci-Fi"},
    {"id": 2, "title": "The Dark Knight", "likes": 300, "dislikes": 20, "publish_year": 2008, "genre": "Action"},
    {"id": 3, "title": "Interstellar", "likes": 250, "dislikes": 10, "publish_year": 2014, "genre": "Sci-Fi"},
]

@app.get("/films")
def get_films():

    return films

@app.get("/films/{id}")
def get_films_id(id: int):
    for film in films:
        if film["id"] == id:

            return film

@app.post("/films")
def create_film(film: FilmModel):
    films.append(film.model_dump())

    return film

@app.patch("/films")
def update_film(id: int, updated: FilmModel):
    for i in range(len(films)):
        if films[i]["id"] == id:
            updated_film = updated.model_dump()

            films[i] = updated_film

            return films[i]

@app.delete("/films/{id}")
def delete_film(id: int):
    for film in films:
        if film["id"] == id:

            return films.remove(film)