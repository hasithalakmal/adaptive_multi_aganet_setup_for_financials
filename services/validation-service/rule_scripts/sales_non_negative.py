def process(sales):
    if sales is None: valid = False
    else:
        try: valid = float(sales) >= 0
        except: valid = False
    return {"valid": valid, "description": "Sales must be non-negative"}