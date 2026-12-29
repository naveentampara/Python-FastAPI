from datetime import datetime, timedelta

from typing_extensions import Annotated

from fastapi import APIRouter, HTTPException, status
from fastapi.params import Depends
from sqlalchemy.orm import Session
from models import User, UserModel
from database import SessionLocal
from passlib.context import CryptContext
from fastapi.security import OAuth2PasswordRequestForm, OAuth2PasswordBearer
router  = APIRouter()

bcrypt = CryptContext(schemes=["bcrypt"],deprecated = 'auto')
oauth2_barer = OAuth2PasswordBearer(tokenUrl="/auth/token")

from jose import jwt , JWTError

SECRET_KEY = 'randomSecretkey'
ALGORITHM = 'HS256'

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

db_session= Annotated[Session, Depends(get_db)]

@router.post("/user/new")
async def create_new_user(db:db_session, user_data:UserModel):
    user = User(
        email=user_data.email,
        username=user_data.username,
        first_name = user_data.first_name,
        last_name  = user_data.last_name,
        hashed_password=bcrypt.hash(user_data.password),
        role=user_data.role,
        is_active = user_data.is_active,
    )
    db.add(user)
    db.commit()
    return user

def authenticate_user(user_name:str, password:str, db):
    user = db.query(User).filter(user_name == User.username).first()
    if not user:
        raise HTTPException(status_code=404, detail="User Not Found")
    if not bcrypt.verify(password, user.hashed_password):
        return False
    return user

def create_access_token(username:str, user_id:int, expires:timedelta):
    encode = {'sub':username, "id":user_id}
    expires = datetime.now() + expires
    encode.update({'exp':expires})
    return jwt.encode(encode, SECRET_KEY, algorithm=ALGORITHM)

def get_current_user(token:Annotated[str, Depends(oauth2_barer)]):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username = payload.get("sub")
        user_id = payload.get('id')
        if username is None or user_id is None:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Could Not Validatae User")
        return {
            "username" : username,
            "id":user_id
        }
    except JWTError:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Could Not Validatae User")
    
@router.post("/token")
async def login_for_access_token(db:db_session, form_data:Annotated[OAuth2PasswordRequestForm , Depends()]):
    user = authenticate_user(user_name=form_data.username, password=form_data.password, db=db)
    if not user:
        return "Authentication Unsuccessful"
    token = create_access_token(user.username, user.id, expires=timedelta(minutes=20))
    return {
    "access_token": token,
    "token_type": "bearer"
    }