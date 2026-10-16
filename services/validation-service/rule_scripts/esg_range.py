def process(*args):
    score = args[0]
    if score is None or not isinstance(score, (int, float)):
        return {"valid": False, "description": "ESG score must be a number"}
    valid = 0 <= score <= 100
    return {
        "valid": valid,
        "description": "Valid ESG score (0-100)" if valid else "ESG score out of range 0-100"
    }