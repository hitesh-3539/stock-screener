# backend/app/core/database.py
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from sqlalchemy.orm import DeclarativeBase
from app.core.config import settings

# Create the async database engine using psycopg
engine = create_async_engine(
    settings.DATABASE_URL,
    echo=False,  # Turn to True if you want to see raw SQL statements in the terminal
)

# Setup the session factory for routing async transactions
async_session_local = async_sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False,
)

# Base class that our database tables will inherit from
class Base(DeclarativeBase):
    pass

# Dependency to yield database sessions to our API endpoints cleanly
async def get_db():
    async with async_session_local() as session:
        try:
            yield session
            await session.commit()
        except Exception:
            await session.rollback()
            raise