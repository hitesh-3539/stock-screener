# backend/app/services/quant/risk_engine.py

def calculate_risk_profile(horizon: int, volatility: int, objective: int, safety: int) -> tuple[int, str]:
    """
    Calculates cumulative risk score and returns a tier string.
    Minimum potential score: 40, Maximum potential score: 120
    """
    total_score = horizon + volatility + objective + safety

    if total_score <= 65:
        tier = "CONSERVATIVE"
    elif total_score <= 95:
        tier = "MODERATE"
    else:
        tier = "AGGRESSIVE"

    return total_score, tier