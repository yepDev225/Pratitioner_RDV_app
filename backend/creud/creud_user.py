from sqlalchemy.orm import Session
from schema.user_schema import UserRequest, EditUserRequest
from database.models import Users
from deps.deps import hash_string
from sqlalchemy.exc import IntegrityError



def create_user(db:Session, userData:UserRequest):
    user_exist = db.query(Users).filter(Users.email == userData.email).first()
    if user_exist:
        raise ValueError("this user already exist")
    userData.hashed_password = hash_string(userData.hashed_password)
    new_user = Users(**userData.model_dump())
    try:
        db.add(new_user)
        db.commit()
        db.refresh(new_user)
    except IntegrityError:
        db.rollback()
        raise ValueError("failed to save this new user")
    return new_user

def get_user_by_id(db:Session, user_id:int)->Users|None:
    return db.query(Users).filter(Users.id == user_id).first()

def edit_user(db:Session, user_data:EditUserRequest, user_id:int) -> Users:
    user = db.query(Users).filter(Users.id == user_id).first()
    if not user:
        raise ValueError("user not found")
    user.names = user_data.names if user_data.names else user.names
    user.email = user_data.email if user_data.email else user.email
    try:
        db.add(user)
        db.commit()
        db.refresh(user)
    except IntegrityError:
        db.rollback()
        raise ValueError("can't edit this user")
    return user