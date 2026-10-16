def process(*args):
    pe, eps = args
    if pe is None or eps is None:
        return {"valid": False, "description": "Missing values"}
    try:
        pe_f, eps_f = float(pe), float(eps)
    except (ValueError, TypeError):
        return {"valid": False, "description": "Non-numeric input"}
    if eps_f <= 0:
        return {"valid": False, "description": "EPS must be positive"}
    if pe_f < 0:
        return {"valid": False, "description": "P/E cannot be negative"}
    if pe_f > 1000:
        return {"valid": False, "description": "Unreasonably high P/E"}
    return {"valid": True, "description": "P/E ratio consistent with EPS"}
