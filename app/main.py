from fastapi import FastAPI, HTTPException, Request
from pydantic import BaseModel, Field, field_validator
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
app = FastAPI()

templates = Jinja2Templates(directory="templates")

genres = {"sci-Fi", "action", "horror"}

class FilmModel(BaseModel):
    id: int
    title: str = Field(..., min_length=1, max_length=25)
    likes: int = Field(default=0, ge=0)
    dislikes: int = Field(default=0, ge=0)
    publish_year: int = Field(ge=1888)
    genre: str 

    @field_validator("title")
    def title_not_null(cls, v):
        if v.strip() == "":
            raise ValueError("Title не должен быть пустым")
        return v
    
    @field_validator("genre")
    def validate_genre(cls, v):
        if v not in genres:
            raise ValueError("Жанр не найден")
        return v

films = [
    {"id": 1, "title": "Inception", "likes": 120, "dislikes": 15, "publish_year": 2010, "genre": "sci-Fi"},
    {"id": 2, "title": "The Dark Knight", "likes": 300, "dislikes": 20, "publish_year": 2008, "genre": "action"},
    {"id": 3, "title": "Saw", "likes": 250, "dislikes": 10, "publish_year": 2004, "genre": "horror"},
]

@app.get("/", response_class=HTMLResponse)
async def root():
    total_count = len(films)

    most_liked = films[0]
    most_disliked = films[0]

    for film in films[1:]:
        if film["likes"] > most_liked["likes"]:
            most_liked = film

        if film["likes"] < most_disliked["likes"]:
            most_disliked = film

    return f"""
    <!DOCTYPE html>
    <html>
      <body>
        <h1>Фильмы | панель администратора</h1>

        <div>Всего в базе есть { total_count } фильмов</div>
        <div>Самый популярный - { most_liked["title"] }</div>
        <div>Самый непопулярный - { most_disliked['title'] }</div>

      </body>
    </html>
    """

@app.get("/api/films")
def get_films():
    return films

@app.get("/api/films/{id}")
def get_films_id(id: int):
    for film in films:
        if film["id"] == id:
            return film

@app.post("/api/films")
def create_film(film: FilmModel):
    for checkId in films:
        if checkId["id"] == film.id:
            raise HTTPException(status_code=400, detail="Такой ID уже существует")

    films.append(film.model_dump())
    return film

@app.patch("/api/films/{id}")
def update_film(id: int, updated: FilmModel):
    for checkId in films:
        if checkId["id"] == updated.id:
            raise HTTPException(status_code=400, detail="Такой ID уже существует")
        
    for i in range(len(films)):
        if films[i]["id"] == id:
            updated_film = updated.model_dump()
            films[i] = updated_film
            return films[i]
    raise HTTPException(status_code=404, detail="Фильм не найден")

@app.delete("/api/films/{id}")
def delete_film(id: int):
    for film in films:
        if film["id"] == id:
            return films.remove(film)