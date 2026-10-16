def process(sector_code):
    approved={"A1","B2","C3","D4","E5"}
    return {"valid": sector_code in approved,
            "description": f"Sector code {sector_code} is {'valid' if sector_code in approved else 'invalid'}"}
