from database import Base
from sqlalchemy import Column, Integer, String, Boolean, ForeignKey
from pydantic import BaseModel, Field


class User(Base):
    __tablename__="users"

    id=Column(Integer, primary_key=True, index=True)
    username=Column(String, unique=True)
    first_name = Column(String)
    last_name  = Column(String)
    email = Column(String, unique=True)
    hashed_password=Column(String)
    role=Column(String)
    is_active = Column(Boolean)




class Todos(Base):
    __tablename__ = "todos"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String)
    description = Column(String)
    priority = Column(String)
    complete = Column(Boolean)
    owner = Column(Integer, ForeignKey("users.id"))
    


class TodoItem(BaseModel):
    title:str = Field(min_length=3)
    description:str = Field(max_len=10)
    priority:str
    complete:bool

class UserModel(BaseModel):
        email:str
        username:str
        first_name:str
        last_name:str
        password:str
        role:str
        is_active:bool