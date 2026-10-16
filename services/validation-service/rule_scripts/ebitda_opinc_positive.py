def process(ebitda, opinc):
    try: ebitda, opinc = float(ebitda), float(opinc)
    except: return {"valid": False, "description": "Non-numeric input"}
    valid = ebitda >= opinc * 0.9
    desc = "EBITDA " + ("covers Operating Income" if valid else f"({ebitda}) is below 90% of OpInc ({opinc})")
    return {"valid": valid, "description": desc}