def process(esg_score):
    try:
        score = float(esg_score)
    except (TypeError, ValueError):
        return {"valid": False, "description": "esg_score is not a numeric value"}
    if 0 <= score <= 100:
        return {"valid": True, "description": "esg_score is within 0-100"}
    return {"valid": False, "description": "esg_score is outside the 0-100 range"}