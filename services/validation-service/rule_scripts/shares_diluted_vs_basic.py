def process(*args):
    basic, diluted = args
    
    try:
        val = float(dilated) >= float(basic)
        if val:
            return {"valid": True, "description": "Diluted shares are greater than or equal to basic shares."}
        else:
            return {"valid": False, "description": "Diluted shares are less than basic shares."}
    except Exception:
        return {"valid": False, "description": "Invalid input, cannot validate share counts."}