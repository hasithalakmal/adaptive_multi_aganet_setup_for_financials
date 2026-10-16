def process(headcount):
    valid = headcount is not None and headcount > 0
    description = f"Headcount {headcount} " + ("is" if valid else "is not") + " greater than zero."
    return {"valid": valid, "description": description}