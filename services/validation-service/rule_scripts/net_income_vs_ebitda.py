def process(*args):
    try:
        netincome, ebitda = map(float, args[:2])
        valid = netincome <= ebitda
        desc = "Net income <= EBITDA" if valid else "Net income exceeds EBITDA"
    except Exception as e:
        valid = False
        desc = f"Invalid input: {e}"
    return {"valid": valid, "description": desc}