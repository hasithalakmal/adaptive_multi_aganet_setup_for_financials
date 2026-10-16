import re

def process(industry_classification):
    if not isinstance(industry_classification, str):
        return {"valid": False, "description": "industry_classification must be a string"}
    cleaned = industry_classification.strip().lower()
    if not cleaned:
        return {"valid": False, "description": "industry_classification is empty"}
    sectors = {"finance", "healthcare", "technology", "manufacturing", "energy", "retail", "agriculture", "transportation", "insurance", "real estate"}
    if not re.fullmatch(r"[a-z][a-z / ]+", cleaned):
        return {"valid": False, "description": "industry_classification contains invalid characters"}
    if cleaned in sectors or any(s in cleaned for s in sectors):
        return {"valid": True, "description": "industry_classification matches known sector taxonomy"}
    return {"valid": False, "description": "industry_classification does not match known sector taxonomy"}