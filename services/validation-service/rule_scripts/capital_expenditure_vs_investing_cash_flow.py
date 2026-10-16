def process(capex_usd_m, investing_cf_usd_m):
    try:
        capex=float(capex_usd_m)
        cf=float(investing_cf_usd_m)
        valid=abs(capex + cf) < 1e-6
    except Exception:
        return {"valid":False,"description":"Invalid numeric input"}
    return {"valid":valid,"description":"Capex matches investing cash flow" if valid else "Capex does not equal negative investing cash flow"}