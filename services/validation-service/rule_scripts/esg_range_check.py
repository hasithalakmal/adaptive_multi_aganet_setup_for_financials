def process(esg_score):
    try:
        score = float(esg_score)
    except (TypeError, ValueError):
        return {"valid": False, "description": "ESG score must be a valid number"}
    if 0 <= score <= 100:
        return {"valid": True, "description": "ESG score is within valid range [0, 100]"}
    return {"valid": False, "description": "ESG score must be between 0 and 100"}