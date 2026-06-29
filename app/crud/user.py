# backend/app/crud/user.py
from sqlalchemy.future import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.models.user import User
from app.schemas.user import UserCreate
from app.core.security import get_password_hash

async def get_user_by_email(db: AsyncSession, email: str) -> User | None:
    """Queries the database to find a user matching the provided email address."""
    result = await db.execute(select(User).where(User.email == email))
    return result.scalar_one_or_none()

async def create_user(db: AsyncSession, user_in: UserCreate) -> User:
    """Hashes the input password and commits a new user record to the database."""
    hashed_pass = get_password_hash(user_in.password)
    db_user = User(
        email=user_in.email,
        hashed_password=hashed_pass,
        is_risk_profile_completed=False
    )
    db.add(db_user)
    await db.flush()  # Populates the database-generated ID onto our object model
    return db_user