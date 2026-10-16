def process(marketcap, pe_ratio, eps, netincome):
    valid = False
    desc = ""
    
    def is_num(v):
        return v is not None and not (isinstance(v, float) and (v != v or v == float('inf') or v == float('-inf')))

    mc = float(marketcap) if is_num(marketcap) else 0.0
    ni = float(netincome) if is_num(netincome) else 0.0
    pe = pe_ratio

    if ni <= 0:
        # PE invalid or convention: Null, Negative, or large positive. Check consistency.
        # Standard: if EPS <= 0, PE is undefined (null) or negative/NA.
        if pe is None:
            valid = True
            desc = "PE ratio is null, consistent with non-positive net income."
        elif is_num(pe):
            if float(pe) < 0:
                valid = True
                desc = "PE ratio is negative, consistent with non-positive net income."
            else:
                valid = False
                desc = "PE ratio is positive despite non-positive net income."
        else:
            valid = False
            desc = "Invalid PE ratio type."
    else:
        # netincome > 0
        if pe is None:
            valid = False
            desc = "PE ratio is null despite positive net income."
        elif is_num(pe):
            if float(pe) > 0:
                valid = True
                desc = "PE ratio is positive, consistent with positive net income."
            else:
                valid = False
                desc = "PE ratio is not positive despite positive net income."
        else:
            valid = False
            desc = "Invalid PE ratio type."

    return {"valid": valid, "description": desc}