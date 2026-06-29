# backend/app/init_db.py
import asyncio
from app.core.database import engine, Base
from app.models.user import User  # This forces SQLAlchemy to load the table template

async def init_models():
    async with engine.begin() as conn:
        # This scans our code models and physically creates the SQL tables
        await conn.run_sync(Base.metadata.create_all)
    print("Database tables initialized successfully.")

if __name__ == "__main__":
    asyncio.run(init_models())