def process(fiscalyearend, reportyear):
    yr = None
    if isinstance(fiscalyearend, str):
        digits = ''.join(c for c in fiscalyearend if c.isdigit())
        if len(digits) >= 4:
            yr = int(digits[:4])
    elif isinstance(fiscalyearend, (int, float)):
        yr = int(fiscalyearend)
    ry = int(reportyear) if reportyear is not None else None
    valid = (yr is not None and ry is not None and yr == ry)
    desc = f"fiscalyearend year ({yr}) {'' if valid else 'does not'} match reportyear ({ry})"
    return {"valid": valid, "description": desc}