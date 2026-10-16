def process(reportyear, fiscalyearend):
    try:
        yr = int(reportyear)
    except (ValueError, TypeError):
        yr = None
    try:
        y, m, d = map(int, fiscalyearend.split('-')[:3])
    except (ValueError, AttributeError, IndexError, TypeError):
        return {"valid": False, "description": "fiscalyearend is not a valid date"}
    if yr is None:
        return {"valid": False, "description": "reportyear is not a valid integer"}
    offset = y - yr
    valid = offset in (-2, -1, 0, 1) and (m, d) not in [(1, 1),]
    desc = f"fiscalyearend {y} OK" if valid else f"offset {offset} too large"
    return {"valid": valid, "description": desc}