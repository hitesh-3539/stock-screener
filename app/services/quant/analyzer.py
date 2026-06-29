# backend/app/services/quant/analyzer.py
import yfinance as yf

def analyze_stock_fundamentals(ticker: str, user_risk_tier: str) -> dict:
    """
    Queries yfinance to extract fundamental and organizational data arrays, 
    and determines risk profile compatibility.
    """
    # Force uppercase formatting for market consistency (e.g., TATASTEEL.NS)
    formatted_ticker = ticker.upper()
    if not formatted_ticker.endswith(".NS") and not "." in formatted_ticker:
        formatted_ticker += ".NS"

    stock = yf.Ticker(formatted_ticker)
    info = stock.info

    if not info or "longName" not in info:
        raise ValueError(f"Ticker asset '{ticker}' could not be identified.")

    # Safely extract shareholding metrics to compute a clean percentage distribution
    insiders = info.get("heldPercentInsiders", 0.0) or 0.0
    institutions = info.get("heldPercentInstitutions", 0.0) or 0.0
    
    # Calculate public floating supply residual
    public_float = max(0.0, 1.0 - (insiders + institutions))

    shareholding = {
        "promoters": round(insiders * 100, 2),
        "institutions": round(institutions * 100, 2),
        "public": round(public_float * 100, 2)
    }

    # Extract foundational balance sheet metrics
    pe_ratio = info.get("trailingPE")
    debt_to_equity = info.get("debtToEquity") # Often returned as percentage scale (e.g., 100.00 = 1:1)

    # Simple compliance check comparing user risk tiers against stock parameters
    risk_alert = "INVESTMENT MATCHES RISK TOLERANCE PROFILE"
    if user_risk_tier == "CONSERVATIVE":
        # Flag alert rules if debt/equity is high or P/E ratio is extended
        if debt_to_equity and debt_to_equity > 150:
            risk_alert = "WARNING: HIGH DEBT LEVERAGE METRIC FOR CONSERVATIVE TIERS"
        elif pe_ratio and pe_ratio > 40:
            risk_alert = "WARNING: HIGH EXTENDED VALUATION RISK DETECTED"

    return {
        "ticker": formatted_ticker,
        "company_name": info.get("longName", "Unknown Entity"),
        "current_price": info.get("currentPrice"),
        "market_cap": info.get("marketCap"),
        "pe_ratio": pe_ratio,
        "eps": info.get("trailingEps"),
        "debt_to_equity": debt_to_equity,
        "fifty_two_week_high": info.get("fiftyTwoWeekHigh"),
        "fifty_two_week_low": info.get("fiftyTwoWeekLow"),
        "shareholding_pattern": shareholding,
        "risk_status_alert": risk_alert
    }