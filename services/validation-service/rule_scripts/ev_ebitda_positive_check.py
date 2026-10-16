def process(*args):
    try:
        ev_ebitda = float(args[0])
        valid = ev_ebitda > 0
        desc = "EV/EBITDA is positive" if valid else "EV/EBITDA must be positive"
    except Exception:
        valid = False
        desc = "Invalid input for EV/EBITDA"
    return {"valid": valid, "description": desc}