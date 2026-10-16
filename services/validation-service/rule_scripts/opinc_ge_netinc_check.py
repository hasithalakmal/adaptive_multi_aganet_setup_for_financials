def process(*args):
    try:
        opinc, netinc = (float(a) for a in args)
    except Exception as e:
        return {"valid": False, "description": f"Invalid input: {e}"}
    if opinc >= netinc:
        return {"valid": True, "description": "Operating Income >= Net Income"}
    return {"valid": False, "description": "Operating Income < Net Income"}