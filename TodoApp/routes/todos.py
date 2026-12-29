from typing import Annotated
from fastapi import Depends, APIRouter, HTTPException
from sqlalchemy.orm import Session
from starlette import status
import models
from models import Todos ,TodoItem
from database import engine, SessionLocal
from routes.auth import get_current_user

router = APIRouter()

models.Base.metadata.create_all(engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

db_session= Annotated[Session, Depends(get_db)]
user_dependency = Annotated[dict, Depends(get_current_user)]

@router.get("/")
async def get_all_todos(user:user_dependency, db:db_session):
    if user is None:
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, detail="Unauthorized user")
    items = db.query(Todos).filter(Todos.owner == user.get("id")).all()
    return items


@router.get("/todo/{id}", status_code = status.HTTP_200_OK)
async def get_todo_by_id(user:user_dependency, db:db_session,id:int):
    if user is None:
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, detail="Unauthorized user")
    item = db.query(Todos).filter(Todos.id == id).filter(Todos.owner == user.id).first()
    if item is None:
        raise HTTPException(status_code = 404, detail="Item not found")
    return item

@router.post("/new", status_code= status.HTTP_201_CREATED)
async def create_new_todo(user:user_dependency, db:db_session, req_item:TodoItem):
    if user is None:
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, detail="Unauthorized user")
    item = Todos(**req_item.dict(), owner=user.get("id"))
    db.add(item)
    db.commit()
    return item

@router.put("/update/{id}", status_code =status.HTTP_204_NO_CONTENT)
async def update_todo(db:db_session, id:int, req_item:TodoItem):
    item = db.query(Todos).filter(Todos.id == id).first()
    print(f"{item}")
    if item is None:
        raise HTTPException(status_code=404,detail="Item not Found")
    item.title = req_item.title
    item.description = req_item.description
    item.complete = req_item.complete
    item.priority = req_item.priority
    db.add(item)
    db.commit()

@router.delete("/delete/{id}", status_code = status.HTTP_204_NO_CONTENT)
async def delete_item(db:db_session, id:int):
    item = db.query(Todos).filter(Todos.id == id).first()
    if item is None:
        raise HTTPException(status_code=404, detail="Item Not Found")
    db.query(Todos).filter(Todos.id == id).delete()
    db.commit()
   
