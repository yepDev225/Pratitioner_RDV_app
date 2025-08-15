from sqlalchemy.orm import Session
from database.models import AvaibleTimes
from sqlalchemy.exc import IntegrityError
from schema.time_schema import TimeRequest

def get_times_by_owner_id(db: Session, owner_id: int)->list[AvaibleTimes] | None:
    return db.query(AvaibleTimes).filter(AvaibleTimes.owner_id == owner_id).all()

def get_times_by_days_id_owner_id(db:Session, days_id:int, owner_id:int)->list[AvaibleTimes] | None:
    return db.query(AvaibleTimes).filter(AvaibleTimes.owner_id == owner_id, AvaibleTimes.date_id == days_id).all()


def create_avaible_time(db:Session, times_data:TimeRequest):
    existing_time = db.query(AvaibleTimes).filter(AvaibleTimes.owner_id == times_data.owner_id, AvaibleTimes.date_id == times_data.date_id, AvaibleTimes.time == times_data.time).first()

    if existing_time:
        raise ValueError("this avaible time is already saved")
    new_time = AvaibleTimes(**times_data.model_dump())
    try:
        db.add(new_time)
        db.commit()
        db.refresh(new_time)
    except IntegrityError:
        db.rollback()
        raise ValueError("failed to save this time")
    return new_time
    