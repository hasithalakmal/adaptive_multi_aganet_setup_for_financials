def process(*args):
    try:
        ebitda, operatingincome = args
        if not all(isinstance(v, (int, float)) for v in (ebitda, operatingincome)):
            return {"valid": False, "description": "Inputs must be numeric"}
        if ebitda >= operatingincome:
            return {"valid": True, "description": "EBITDA is consistent with operating income"}
        return {"valid": False, "description": "EBITDA less than operating income"}
    except Exception as e:
        return {"valid": False, "description": str(e)}