def process(*args):
    try:
        diluted, basic = args
        valid = diluted >= basic if None not in (diluted, basic) else False
        return {"valid": valid, "description": "Diluted shares >= basic shares" if valid else "Diluted shares must be >= basic shares"}
    except Exception as e:
        return {"valid": False, "description": str(e)}