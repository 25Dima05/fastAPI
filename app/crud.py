from sqlalchemy.orm import Session
from typing import Optional, List

from app import models, schemas

def create_film(db: Session, film: schemas.FilmCreate) -> models.Film:
    db_film = models.Film(**film.model_dump())
    db.add(db_film)
    db.commit()
    db.refresh(db_film)
    return db_film

def get_film(db: Session, film_id: int) -> Optional[models.Film]:
    return db.query(models.Film).filter(models.Film.id == film_id).first()

def list_films(db: Session) -> List[models.Film]:
    return db.query(models.Film).all()

def update_film(
    db: Session,
    film_id: int,
    film_update: schemas.FilmUpdate
) -> Optional[models.Film]:
    db_film = get_film(db, film_id)
    if not db_film:
        return None

    update_data = film_update.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_film, key, value)

    db.commit()
    db.refresh(db_film)
    return db_film

def delete_film(db: Session, film_id: int) -> bool:
    db_film = get_film(db, film_id)
    if not db_film:
        return False
    db.delete(db_film)
    db.commit()
    return True