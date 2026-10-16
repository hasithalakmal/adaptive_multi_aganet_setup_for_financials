def process(*args):
    total_liabilities, long_term_debt, short_term_debt, current_liabilities = args
    try:
        total=float(total_liabilities)
        ltd=float(long_term_debt)
        std=float(short_term_debt)
        cl=float(current_liabilities)
    except Exception:
        return {"valid":False,"description":"non-numeric input"}
    if abs(total-(ltd+std+cl))<1e-6:
        return {"valid":True,"description":"total liabilities match the sum of components"}
    else:
        return {"valid":False,"description":"total liabilities do not match the sum of components"}
