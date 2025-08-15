from sqlalchemy.orm import Session
from database.models import AvaibleDays
from schema.day_schema import DayRequest
from sqlalchemy.exc import IntegrityError

def get_days_by_owner_id(db: Session, owner_id: int)->list[AvaibleDays] | None:
    return db.query(AvaibleDays).filter(AvaibleDays.owner_id == owner_id).all()

def create_avaible_day(db:Session, days_data:DayRequest):
    existing_day = db.query(AvaibleDays).filter(AvaibleDays.owner_id == days_data.owner_id, AvaibleDays.date == days_data.date).first()

    if existing_day:
        raise ValueError("this avaible day is already saved")
    new_days = AvaibleDays(**days_data.model_dump())
    try:
        db.add(new_days)
        db.commit()
        db.refresh(new_days)
    except IntegrityError:
        db.rollback()
        raise ValueError("failed to save this date")
    return new_days
    