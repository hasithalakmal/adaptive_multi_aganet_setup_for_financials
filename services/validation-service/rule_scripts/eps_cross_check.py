import re
def process(*args):
    try:
        pat, hc, eps = args[:3]
        if not pat or not hc or not eps or not all(isinstance(x, (int, float)) for x in [pat, hc, eps]):
            return {"valid": False, "description": "Invalid inputs"}
        if hc == 0 or eps == 0:
            return {"valid": hc == 0 and eps == 0, "description": "Zero hedge"}
        heps = pat / hc
        if heps == 0:
            return {"valid": eps == 0, "description": "Zero check"}
        ratio = abs(heps / eps)
        return {"valid": 0.5 <= ratio <= 2.0, "description": "EPS cross-check failed"}
    except Exception:
        return {"valid": False, "description": "Error"}