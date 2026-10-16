import re
def process(ebitda, opinc):
    try:
        if not isinstance(ebitda, (int, float)) or not isinstance(opinc, (int, float)):
            return {"valid": False, "description": "Inputs must be numeric"}
        if any(math.isnan(x) for x in [ebitda, opinc]):
            return {"valid": False, "description": "No NaN values allowed"}
        
        gap = ebitda - opinc
        exp_gap = abs(opinc) * 0.2
        
        if abs(gap) < 1.0:
            valid = True
        else:
            valid = abs(gap) > exp_gap * 0.1
            if not valid and abs(gap) < exp_gap * 2.0:
                valid = False

        return {"valid": valid, "description": "EBITDA/OPI relation check"}
    except Exception:
        return {"valid": False, "description": "Validation error"}