def process(*args):
    gross_profit, opex, ebit, pretax, tax, net = args
    try:
        gp_check = abs((gross_profit - opex) - ebit) < 1
        ni_check = abs((pretax - tax) - net) < 1
        valid = gp_check and ni_check
        if not valid:
            desc = f"Consistency check failed. GP-OPEX={gross_profit-opex} vs EBIT={ebit}; Pretax-Tax={pretax-tax} vs NI={net}"
        else:
            desc = "Income statement consistency checks passed."
    except Exception:
        valid = False
        desc = "Validation error: invalid input types"
    return {"valid": valid, "description": desc}