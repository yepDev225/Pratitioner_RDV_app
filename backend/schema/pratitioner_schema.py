from pydantic import BaseModel, Field
from typing import Optional
from database.models import Speciality

class PratitionerRequest(BaseModel):

    image:Optional[str] = None
    speciality:Optional[Speciality] = Field(default=Speciality.GENERALE)
    office_number:Optional[str] = None
    adress:Optional[str] = None
    language:Optional[str] = None
    bio:Optional[str] = None

class PratitionerResponse(BaseModel):

    names :str
    email :str 
    image:str 
    speciality:Speciality
    office_number:str 
    adress:str 
    language:str 
    bio:str
    dates:list[dict]



