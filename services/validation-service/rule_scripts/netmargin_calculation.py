def process(*args):
    netmarginpct, netincome, sales = args
    try:
        calc = (netincome / sales) * 100 if sales else None
        valid = calc is not None and abs(netmarginpct - calc) <= 0.01
        desc = f"{'Valid' if valid else 'Invalid'}: expected {calc:.2f}%" if calc is not None else "Invalid: sales is zero"
    except Exception as e:
        valid = False
        desc = f"Error: {e}"
    return {"valid": valid, "description": desc}
