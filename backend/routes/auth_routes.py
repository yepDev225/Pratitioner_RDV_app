from fastapi import APIRouter, HTTPException, Depends
from starlette import status
from schema.user_schema import UserRequest, UserPratitionerResponse, UserResponse
from deps.deps import db_dependency, check_string, create_token, user_dependency
from creud.creud_user import create_user, get_user_by_id
from creud.creud_pratitioner import create_pratitioner, get_pratitioner_by_owner_id
from database.models import Role
from schema.pratitioner_schema import PratitionerRequest
from schema.token_schema import Token
from fastapi.security import OAuth2PasswordRequestForm
from database.models import Users
from typing import Annotated

route = APIRouter(
    prefix="/auth",
    tags=["auth"]
)

@route.post("/create_user", status_code=status.HTTP_201_CREATED)
async def create_new_user(user_data:UserRequest, db:db_dependency):
    try:
        user = create_user(db, user_data)
    except ValueError as e:
        if "already" in str(e):
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=str(e))
        else:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
    else:
        if user.role == Role.PRATITIONER:
            new_prat = PratitionerRequest()
            try:
                prat = create_pratitioner(db, new_prat, user.id)
            except ValueError as e:
                if "already" in str(e):
                    raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=str(e))
                else:
                    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))

@route.post("/token", status_code=status.HTTP_200_OK, response_model=Token)
async def login_user(user_data:Annotated[OAuth2PasswordRequestForm, Depends()], db:db_dependency):
    user = db.query(Users).filter(Users.email == user_data.username).first()
    if user is None or not check_string(user_data.password, user.hashed_password):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="email or password in incorrect")
    token = create_token(user.email, user.id, user.role)

    return Token(**{"access_token":token, "token_type": "Bearer"})

@route.get('/me', status_code=status.HTTP_200_OK , response_model=str)
async def get_curent_user_role(user:user_dependency):
    return user.role
    
@route.get("/user", status_code=status.HTTP_200_OK, response_class=UserPratitionerResponse | UserResponse)
async def get_user_active(db:db_dependency, user:user_dependency):
    user = get_user_by_id(db, user.id)
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="user unauthorized")
    if user.role == Role.PRATITIONER:
        pratitioner = get_pratitioner_by_owner_id(db, user.id)
        if not pratitioner:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="user unauthorized")
        
        prat = UserPratitionerResponse(id=user.id,
                                       names=user.names,
                                       email=user.email,
                                       role=user.role,
                                       image=pratitioner.image,
                                       speciality=pratitioner.speciality,
                                       office_number=pratitioner.office_number,
                                       address=pratitioner.adress,
                                       language=pratitioner.language,
                                       bio=pratitioner.bio
                                       )
        return prat
    else:
        return UserResponse(id=user.id,
                            names=user.names,
                            email=user.email,
                            role=user.role)