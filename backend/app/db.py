from ..settings import DATABASE_URL
from sqlmodel import create_engine, SQLModel
from .models import job

engine = create_engine(DATABASE_URL or "", echo=True)

def create_db_and_tables():
    SQLModel.metadata.create_all(engine)