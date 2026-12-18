from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker,DeclarativeBase
from digital_banking_management_system.core.config import settings

engine = create_engine(settings.DATABASE_URL,echo=settings.DEBUG)

SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False
)

class Base(DeclarativeBase):
    pass

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()