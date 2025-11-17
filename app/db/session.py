"""SQLAlchemy engine and session.

Provides SessionLocal and get_db() dependency for FastAPI.
"""
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.core.config import settings

engine = create_engine(str(settings.DATABASE_URL), future=True)

SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False, future=True)


def get_db():
    """Yield a database session for dependency injection in FastAPI routes.

    Yields:
        Session: a SQLAlchemy session
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()