def process(*args):
    try:
        op, ebitda = args
        valid = op <= ebitda
        desc = "Operating income cannot exceed EBITDA" if valid else "Operating income exceeds EBITDA"
    except Exception as e:
        valid = False
        desc = f"Invalid input: {e}"
    return {"valid": valid, "description": desc}
