from pathlib import Path

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker
from app.core.config import settings

BASE_DIR = Path(__file__).resolve().parents[2]
    
DATABASE_URL = f"sqlite:///{(BASE_DIR / 'employee_management.db').as_posix()}"

engine = create_engine(settings.DATABASE_URL,connect_args={"check_same_thread": False})

SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    expire_on_commit=False
)


class Base(DeclarativeBase):
    pass


def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()