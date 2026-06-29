# backend/app/models/user.py
from sqlalchemy import Column, Integer, String, Boolean
from app.core.database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    
    # Risk Profile Parameters
    is_risk_profile_completed = Column(Boolean, default=False, nullable=False)
    risk_score = Column(Integer, nullable=True)  # Cumulative points (40 - 120)
    risk_tier = Column(String, nullable=True)    # "CONSERVATIVE", "MODERATE", "AGGRESSIVE"