from database import Base
from sqlalchemy import Column, Integer, String, Boolean
from pydantic import BaseModel, Field


class Todos(Base):
    __tablename__ = "todos"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String)
    description = Column(String)
    priority = Column(String)
    complete = Column(Boolean)
    


class TodoItem(BaseModel):
    title:str = Field(min_length=3)
    description:str = Field(max_len=10)
    priority:str
    complete:bool