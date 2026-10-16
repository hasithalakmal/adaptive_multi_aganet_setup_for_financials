def process(*args):
    pe, eps = args
    try:
        pe = float(pe)
        eps = float(eps)
    except (ValueError, TypeError):
        return {"valid": False, "description": "Peer not numeric"}
    if eps > 0 and pe < 0:
        return {"valid": False, "description": "PE negative while EPS positive"}
    if eps < 0 and pe > 0:
        return {"valid": False, "description": "PE positive while EPS negative"}
    if eps == 0:
        return {"valid": False, "description": "EPS zero, PE undefined"}
    return {"valid": True, "description": "PE consistent with EPS sign"}