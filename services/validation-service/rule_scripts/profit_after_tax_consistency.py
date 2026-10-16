import math
def process(profit_before_tax, tax_charge, profit_after_tax):
    try:
        pbt, tc, pat = float(profit_before_tax), float(tax_charge), float(profit_after_tax)
        expected = pbt - tc
        ok = math.isclose(expected, pat, rel_tol=1e-5, abs_tol=1e-2)
    except (TypeError, ValueError):
        ok = False
    desc = f"profit_after_tax ({profit_after_tax}) " + ("matches" if ok else "does not match") + f" profit_before_tax ({profit_before_tax}) - tax_charge ({tax_charge})"
    return {"valid": ok, "description": desc}