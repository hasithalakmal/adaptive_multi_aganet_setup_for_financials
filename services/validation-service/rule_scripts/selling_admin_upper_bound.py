def process(*args):
    try:
        turnover, admin = float(args[0]), float(args[1])
        valid = admin <= turnover
        desc = f"{admin} {'>' if not valid else '<='} {turnover}"
    except Exception as e:
        valid = False
        desc = str(e)
    return {"valid": valid, "description": desc}