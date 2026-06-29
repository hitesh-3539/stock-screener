# backend/app/schemas/user.py
from pydantic import BaseModel, EmailStr, Field
from typing import Optional

# Base properties shared across schemas
class UserBase(BaseModel):
    email: EmailStr

# Schema used when registering a new user
class UserCreate(UserBase):
    password: str = Field(..., min_length=6, description="Password must be at least 6 characters long")

# Schema used when sending user profiles back to the frontend dashboard
class UserResponse(UserBase):
    id: int
    is_risk_profile_completed: bool
    risk_score: Optional[int] = None
    risk_tier: Optional[str] = None

    class Config:
        from_attributes = True

# Schema for incoming 4-Question Risk Quiz submissions
class RiskAssessmentSubmit(BaseModel):
    horizon_score: int = Field(..., description="Score for Horizon: 10, 20, or 30")
    volatility_score: int = Field(..., description="Score for Volatility tolerance: 10, 20, or 30")
    objective_score: int = Field(..., description="Score for Financial Goal: 10, 20, or 30")
    safety_net_score: int = Field(..., description="Score for Emergency Fund: 10, 20, or 30")