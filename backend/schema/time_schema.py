from pydantic import BaseModel
from datetime import time

class TimeRequest(BaseModel):

    time: time
    owner_id:int
    date_id: int