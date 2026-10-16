def process(grossprofit, sales, netincome, grossmarginpct, netmarginpct):
    def safe_div(n, d): return n / d if d else 0
    gm = safe_div(grossprofit, sales)
    nm = safe_div(netincome, sales)
    tol = 0.01
    valid = abs(grossmarginpct - gm) < tol and abs(netmarginpct - nm) < tol
    desc = "Margin percentages consistent with financial data" if valid else "Mismatch in margin percentages"
    return {"valid": valid, "description": desc}
