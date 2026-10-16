def process(*args):
    try:
        basic = float(args[0]) if args[0] is not None else 0.0
        diluted = float(args[1]) if args[1] is not None else 0.0
        valid = diluted >= basic
        return {"valid": valid, "description": f"Diluted shares ({diluted}) is {'greater than or equal to' if valid else 'less than'} basic shares ({basic})"}
    except (ValueError, TypeError):
        return {"valid": False, "description": "Invalid input: shares must be numeric"}