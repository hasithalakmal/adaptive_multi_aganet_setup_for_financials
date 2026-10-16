def process(*args):
    if len(args)!=3:
        return {"valid":False,"description":"expected 3 arguments: profit_before_tax, tax_charge, profit_after_tax"}
    profit_before_tax, tax_charge, profit_after_tax = args
    try:
        expected = profit_before_tax - tax_charge
        valid = abs(expected - profit_after_tax) < 1e-6
        desc = "valid" if valid else f"expected {expected}, got {profit_after_tax}"
        return {"valid":valid,"description":desc}
    except Exception as e:
        return {"valid":False,"description":str(e)}