def process(rev, grossp, gm):
    try:
        expected = rev * gm / 100
        valid = abs(grossp - expected) < 0.01
        return {"valid": valid, "description": f"Gross Profit {grossp} {'matches' if valid else 'does not match'} Revenue*GM/100 = {expected:.2f}"}
    except (TypeError, ZeroDivisionError):
        return {"valid": False, "description": "Invalid input: unable to compute or compare"}