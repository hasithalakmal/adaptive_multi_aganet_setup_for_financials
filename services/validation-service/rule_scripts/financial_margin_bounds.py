def process(gm, om, nm):
    try:
        gm, om, nm = [float(x) for x in (gm, om, nm)]
    except (TypeError, ValueError):
        return {"valid": False, "description": "Margins must be numeric"}
    # Detect scale: if any value > 1, assume percent scale (0-100)
    max_margin = max(abs(gm), abs(om), abs(nm))
    upper = 100 if max_margin > 1 else 1
    valid_range = all(-1e-9 <= m <= upper + 1e-9 for m in (gm, om, nm))
    order_valid = gm >= om - 1e-9 and om >= nm - 1e-9
    if valid_range and order_valid:
        return {"valid": True, "description": "Margins within bounds and GM>=OM>=NM"}
    msg = ""
    if not valid_range:
        msg += "Margin out of range [0,{}]".format(upper)
    if not order_valid:
        msg += (";" if msg else "") + " GM>=OM>=NM violated"
    return {"valid": False, "description": msg or "Invalid margins"}