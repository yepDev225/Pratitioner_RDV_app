from pydantic import BaseModel, Field
from database.models import Role, Speciality
from typing import Optional

class UserRequest(BaseModel):

    names :str = Field(min_length=2, max_length=100)
    email :str = Field(min_length=2)
    hashed_password :str = Field(min_length=8)
    role :Role

class EditUserRequest(BaseModel):
    names :Optional[str] = None
    email :Optional[str] = None

class UserResponse(BaseModel):

    id:int
    names :str 
    email :str
    role :Role

class UserPratitionerResponse(BaseModel):

    id:int
    names :str 
    email :str
    role :Role
    image:str | None
    speciality:Speciality | None
    office_number:str | None
    adress:str | None 
    language:str | None 
    bio:str | None 

class EditPratitionerUserRequest(BaseModel):
    names :Optional[str] = None
    email :Optional[str] = None
    image:Optional[str] = None
    speciality:Optional[Speciality] = Field(default=Speciality.GENERALE)
    office_number:Optional[str] = None
    adress:Optional[str] = None
    language:Optional[str] = None
    bio:Optional[str] = None
