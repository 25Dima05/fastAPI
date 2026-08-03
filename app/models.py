from .db import Base
from sqlalchemy import Column, Integer, String

class Film(Base):
    __tablename__ = "films"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    year = Column(Integer, nullable=False)
    genre = Column(String, nullable=True)
    likes = Column(Integer)
    dislikes = Column(Integer)