def process(operatingincome, sales):
    try:
        oi = float(operatingincome)
        s = float(sales)
        valid = oi < s
        desc = 'Operating income within bounds' if valid else 'Operating income exceeds sales'
    except (TypeError, ValueError, ZeroDivisionError):
        valid = False
        desc = 'Invalid input values'
    return {"valid": valid, "description": desc}