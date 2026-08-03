from pydantic import BaseModel
from typing import Optional

class FilmBase(BaseModel):
    title: str
    year: int
    genre: str
    likes: Optional[str] = None
    dislikes: Optional[str] = None
    
class FilmCreate(FilmBase):
    pass

class FilmUpdate(BaseModel):
    title: Optional[str] = None
    year: Optional[str] = None
    genre: Optional[str] = None
    likes: Optional[str] = None
    dislikes: Optional[str] = None

    
class FilmResponse(FilmBase):
    id: int
    pass