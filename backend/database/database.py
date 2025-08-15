from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from database import models
from dotenv import load_dotenv
from os import getenv

load_dotenv()
DATABASE_URL = getenv("DATABASE_URL")
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread":False })

sessionlocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def get_db():
    db = sessionlocal()
    try:
        yield db
    finally:
        db.close()

def init_db():
    models.Base.metadata.create_all(bind=engine)

