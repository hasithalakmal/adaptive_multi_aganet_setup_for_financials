def process(*args):
    eps, netinc = args
    try:
        eps_f, netinc_f = float(eps), float(netinc)
    except (TypeError, ValueError):
        return {"valid": False, "description": "Inputs could not be converted to numeric values."}
    if eps_f == 0 or netinc_f == 0:
        return {"valid": True, "description": "Zero value; sign check not applicable."}
    valid = (eps_f > 0 and netinc_f > 0) or (eps_f < 0 and netinc_f < 0)
    desc = "EPS and Net Income share the same sign." if valid else "EPS and Net Income have mismatched signs; verify share count or data accuracy."
    return {"valid": valid, "description": desc}
