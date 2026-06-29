# backend/app/api/v1/endpoints/screener.py
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.api.v1.dependencies import get_current_user
from app.models.user import User
from app.schemas.user import UserResponse, RiskAssessmentSubmit
from app.schemas.screener import StockSnapshotResponse  # Import new response schema
from app.services.quant.risk_engine import calculate_risk_profile
from app.services.quant.analyzer import analyze_stock_fundamentals  # Import engine wrapper

router = APIRouter()

@router.post("/risk-assessment", response_model=UserResponse)
async def submit_risk_assessment(
    payload: RiskAssessmentSubmit,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    total_score, tier = calculate_risk_profile(
        horizon=payload.horizon_score,
        volatility=payload.volatility_score,
        objective=payload.objective_score,
        safety=payload.safety_net_score
    )
    current_user.risk_score = total_score
    current_user.risk_tier = tier
    current_user.is_risk_profile_completed = True
    
    db.add(current_user)
    await db.flush()
    return current_user

@router.get("/snapshot/{ticker}", response_model=StockSnapshotResponse)
async def get_ticker_snapshot(
    ticker: str,
    current_user: User = Depends(get_current_user)
):
    """
    Protected Endpoint: Fetches real-time fundamental financial metrics, 
    shareholding structures, and calculates risk profiling alerts.
    """
    # Enforce mandatory risk quiz completion rule before unlocking asset analysis
    if not current_user.is_risk_profile_completed:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access Denied: Please complete your investor profile configuration to unlock asset metrics."
        )
    try:
        data = analyze_stock_fundamentals(ticker, current_user.risk_tier)
        return data
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e)
        )