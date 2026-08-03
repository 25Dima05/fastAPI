
from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app import db, models, schemas, crud

app = FastAPI()

@app.post("/api/films", response_model=schemas.FilmResponse, status_code=status.HTTP_201_CREATED)
def create_film(film: schemas.FilmCreate, db: Session = Depends(db.get_db)):
    existing = db.query(models.Film).filter(models.Film.title == film.title).first()

    if existing:
        raise HTTPException(status_code=400, detail="Film with this title already exists")
    
    return crud.create_film(db, film)

@app.get("/api/films", response_model=List[schemas.FilmResponse])
def list_films(db: Session = Depends(db.get_db)):
    return crud.list_films(db)

@app.get("/api/films/{film_id}", response_model=schemas.FilmResponse)
def get_film_by_id(film_id: int, db: Session = Depends(db.get_db)):
    film = crud.get_film(db, film_id)

    if not film:
        raise HTTPException(status_code=404, detail="Film not found")
    return film

@app.put("/api/films/{film_id}", response_model=schemas.FilmResponse)
def update_film(
    film_id: int,
    film_update: schemas.FilmUpdate,
    db: Session = Depends(db.get_db)
):
    updated_film = crud.update_film(db, film_id, film_update)

    if not updated_film:
        raise HTTPException(status_code=404, detail="Film not found")
    return updated_film

@app.delete("/api/films/{film_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_film(film_id: int, db: Session = Depends(db.get_db)):
    deleted = crud.delete_film(db, film_id)
    
    if not deleted:
        raise HTTPException(status_code=404, detail="Film not found")