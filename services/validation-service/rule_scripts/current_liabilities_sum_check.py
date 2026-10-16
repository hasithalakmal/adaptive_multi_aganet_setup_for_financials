def process(*args):
    if len(args)!=4:
        return {"valid":False,"description":"Expected 4 arguments"}
    short_term, trade, other, total = args
    try:
        calc = float(short_term)+float(trade)+float(other)
        total_f = float(total)
    except Exception:
        return {"valid":False,"description":"Non-numeric input"}
    valid = abs(calc-total_f)<1e-6
    desc = "Sum matches total" if valid else f"Sum {calc} != total {total_f}"
    return {"valid":valid,"description":desc}