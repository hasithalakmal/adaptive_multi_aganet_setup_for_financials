def process(reportyear, fiscalyearend):
    try:
        fy = int(reportyear)
        y = int(str(fiscalyearend)[:4])
        valid = (fy == y)
        desc = f"Year match: {fy} == {y}" if valid else f"Year mismatch: {fy} != {y}"
        return {"valid": valid, "description": desc}
    except (ValueError, TypeError):
        return {"valid": False, "description": "Invalid input format"}