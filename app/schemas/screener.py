# backend/app/schemas/screener.py
from pydantic import BaseModel
from typing import Dict, Optional

class StockSnapshotResponse(BaseModel):
    ticker: str
    company_name: str
    current_price: Optional[float] = None
    market_cap: Optional[float] = None
    pe_ratio: Optional[float] = None
    eps: Optional[float] = None
    debt_to_equity: Optional[float] = None
    fifty_two_week_high: Optional[float] = None
    fifty_two_week_low: Optional[float] = None
    shareholding_pattern: Dict[str, float]
    risk_status_alert: str