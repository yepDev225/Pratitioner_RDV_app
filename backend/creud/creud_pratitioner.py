from sqlalchemy.orm import Session
from schema.pratitioner_schema import PratitionerRequest
from database.models import Pratitioners
from sqlalchemy.exc import IntegrityError

def create_pratitioner(db: Session, user_data:PratitionerRequest, owner_id):
    exist_prat = db.query(Pratitioners).filter(Pratitioners.owner_id == owner_id).first()
    if exist_prat:
        raise ValueError("this Practitioner already exist")
    new_prat = Pratitioners(**user_data.model_dump(), owner_id=owner_id)
    try:
        db.add(new_prat)
        db.commit()
        db.refresh(new_prat)
    except IntegrityError:
        db.rollback()
        raise ValueError("we can't save this Practitioner")
    return new_prat

def get_pratitioners(db:Session)->list[Pratitioners]:
    return db.query(Pratitioners).all()

def get_pratitioner_by_id(db:Session, prat_id:int)->Pratitioners:
    return db.query(Pratitioners).filter(Pratitioners.id == prat_id).first()


def get_pratitioner_by_owner_id(db:Session, owner_id:int)->Pratitioners:
    return db.query(Pratitioners).filter(Pratitioners.owner_id == owner_id).first()

def edit_pratitioner(db:Session, prat_data:PratitionerRequest, user_id:int):
    prat = db.query(Pratitioners).filter(Pratitioners.owner_id == user_id).first()
    if not prat:
        ValueError("pratitioner not found")
    prat.image = prat_data.image if prat_data.image else prat.image
    prat.speciality = prat_data.speciality if prat_data.speciality else prat.speciality
    prat.office_number = prat_data.office_number if prat_data.office_number else prat.office_number
    prat.adress = prat_data.adress if prat_data.adress else prat.adress
    prat.language = prat_data.language if prat_data.language else prat.language
    prat.bio = prat_data.bio if prat_data.bio else prat.bio

    try:
        db.add(prat)
        db.commit()
        db.refresh(prat)
    except IntegrityError:
        db.rollback()
        raise ValueError("can't edit this pratitioner")
    return prat