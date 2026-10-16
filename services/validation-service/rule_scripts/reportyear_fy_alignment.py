
def process(*args):
    try:
        if len(args) < 2 or args[0] is None or args[1] is None:
            return {"valid": False, "description": "Missing required fields."}
        ry = int(args[0])
        fe = str(args[1])
        fy = int(fe[:4]) if len(fe) >= 4 else int(fe)
        valid = (abs(ry - fy) <= 1)
        desc = "Aligned within one year." if valid else f"Mismatch: reportyear={ry}, fiscalyearend={fy}."
        return {"valid": valid, "description": desc}
    except (ValueError, TypeError) as e:
        return {"valid": False, "description": f"Invalid input: {e}"}
