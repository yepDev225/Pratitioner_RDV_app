from pydantic import BaseModel
from datetime import date

class DayRequest(BaseModel):

    date:date
    owner_id:int