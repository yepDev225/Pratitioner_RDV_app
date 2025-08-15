from fastapi import Depends, HTTPException
from sqlalchemy.orm import Session
from database.database import get_db
from passlib.context import CryptContext
from typing import Annotated
from datetime import datetime, timedelta, timezone
from jose import jwt, JWTError
from os import getenv
from dotenv import load_dotenv
from starlette import status
from database.models import Users
from fastapi.security import OAuth2PasswordBearer

load_dotenv()

secret_key = getenv("JWT_SECRET_KEY")
alg = getenv("JWT_ALGORITHM")

oauth_bearer = OAuth2PasswordBearer(tokenUrl="/auth/token")
token_dependency = Annotated[str, Depends(oauth_bearer)]

bcrypt_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
db_dependency = Annotated[Session, Depends(get_db)]


def hash_string(s:str)->str:
    return bcrypt_context.hash(s)

def check_string(s:str, hash_s:str)->bool:
    try:
        return bcrypt_context.verify(s, hash_s)
    except:
        return False
    
def create_token(email, id, role):
    payload = {"sub": email, "id": id, "role": role}
    expiration_time = datetime.now(timezone.utc) + timedelta(minutes=30)
    payload["exp"]=expiration_time
    return jwt.encode(payload, secret_key, alg)

async def get_current_user(db:db_dependency, token:token_dependency):
    credentials = HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Unauthorized")
    try:
        decode = jwt.decode(token, secret_key, algorithms=[alg])
    except JWTError:
        raise credentials
    email = decode.get('sub')
    id = decode.get('id')
    role = decode.get('role')
    if email is None or id is None or role is None:
        raise credentials
    user = db.query(Users).filter(Users.id == id).first()
    if not user:
        raise credentials
    return user

user_dependency = Annotated[Users, Depends(get_current_user)]