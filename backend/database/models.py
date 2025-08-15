from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy import Column, Integer, String, ForeignKey, Enum as sqlalchemyEnum, DateTime, Date, Time
from datetime import datetime, timezone
from enum import Enum

Base = declarative_base()

class Role(str, Enum):

    PATIENT = "patient"
    PRATITIONER = "pratitioner"

class Speciality(str, Enum):

    CARDIOLOGIE = "cardiologie"
    DERMATOLOGIE = "dermatologie"
    GENERALE = "Médecine Générale"
    PEDIATRIE = "Pédiatrie"
    OPHTAMOLOGIE = "ophtalmologie"

class Users(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    names = Column(String)
    email = Column(String, index=True, unique=True)
    hashed_password = Column(String)
    role = Column(sqlalchemyEnum(Role))
    created_at = Column(DateTime, default=datetime.now(timezone.utc))

class Pratitioners(Base):
    __tablename__ = "pratitioners"

    id = Column(Integer, primary_key=True, index=True)
    image = Column(String, nullable=True)
    speciality = Column(sqlalchemyEnum(Speciality), default=Speciality.GENERALE)
    office_number = Column(String, nullable=True, index=True)
    adress = Column(String, nullable=True)
    language = Column(String, default="Français")
    bio = Column(String, nullable=True)
    owner_id = Column(Integer, ForeignKey('users.id'), index=True, nullable=False)

class Rdvs(Base):
    __tablename__ = "rdvs"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String)
    patient_id = Column(Integer, ForeignKey("users.id"), index=True)
    practitioner_id = Column(Integer, ForeignKey("pratitioners.id"), index=True)
    date_id = Column(Integer, ForeignKey("avaible_days.id"), index=True)
    time_id = Column(Integer, ForeignKey("avaible_times.id"), index=True)
    resume = Column(String, default=None, nullable=True)
    created_at = Column(DateTime, default=datetime.now(timezone.utc))


class AvaibleDays(Base):
    __tablename__ = "avaible_days"

    id = Column(Integer, primary_key=True, index=True)
    date = Column(Date)
    owner_id = Column(Integer, ForeignKey("pratitioners.id"), index=True)

class AvaibleTimes(Base):
    __tablename__ = "avaible_times"

    id = Column(Integer, primary_key=True, index=True)
    time = Column(Time)
    owner_id = Column(Integer, ForeignKey("pratitioners.id"), index=True)
    date_id = Column(Integer, ForeignKey("avaible_days.id"), index=True)