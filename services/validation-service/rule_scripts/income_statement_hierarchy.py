def process(*args):
    gp, sga, rd, oi = args
    try:
        expected = gp - sga - rd
        tolerance = max(0.5, abs(expected) * 0.01)
        valid = abs(oi - expected) <= tolerance
        return {"valid": valid, "description": f"Operating Income {oi:.2f} vs expected {expected:.2f} (Gross Profit - SGA - R&D)"}
    except Exception as e:
        return {"valid": False, "description": f"Validation error: {e}"}
