def process(*args):
    ocf, icf, fcf = args
    valid = all(v != 0 for v in (ocf, icf, fcf))
    if valid and min(abs(ocf), abs(icf), abs(fcf)) > 1e6 and max(abs(ocf), abs(icf), abs(fcf)) > 1e8:
        valid = False
    return {"valid": valid, "description": "Cash-flow components valid if none are zero and magnitudes are plausible"}