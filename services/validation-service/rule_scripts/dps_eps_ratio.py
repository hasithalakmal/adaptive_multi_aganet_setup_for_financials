def process(dps, eps_basic):
    try:
        if eps_basic == 0:
            return {"valid": False, "description": "EPS basic is zero, cannot compute payout ratio"}
        ratio = float(dps) / float(eps_basic)
        if 0 <= ratio <= 1.5:
            return {"valid": True, "description": f"Dividend payout ratio {ratio:.3f} is within [0, 1.5]"}
        else:
            return {"valid": False, "description": f"Dividend payout ratio {ratio:.3f} is outside [0, 1.5]"}
    except (ValueError, TypeError):
        return {"valid": False, "description": "Invalid input: could not compute payout ratio"}