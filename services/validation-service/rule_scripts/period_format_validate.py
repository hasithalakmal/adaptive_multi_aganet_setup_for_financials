import re
def process(*args):
    rp = str(args[0])
    if re.fullmatch(r'\d{4}', rp):
        return {"valid": True, "description": f"{rp} is a valid year"}
    if re.fullmatch(r'\d{4}-\d{2}-\d{2}', rp):
        return {"valid": True, "description": f"{rp} is a valid date"}
    return {"valid": False, "description": f"Invalid format: {rp}"}