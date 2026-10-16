def process(*args):
    if len(args)!=3:
        return {"valid":False,"description":"Expected 3 arguments"}
    pb, tax, pa = args
    try:
        pb_f=float(pb); tax_f=float(tax); pa_f=float(pa)
    except Exception:
        return {"valid":False,"description":"Non-numeric input"}
    valid=abs(pb_f - tax_f - pa_f) < 1e-6
    desc="profit_after_tax matches calculation" if valid else "profit_after_tax mismatch"
    return {"valid":valid,"description":desc}