def process(*args):
    mcap, shares, eps, ni = args
    valid = True
    desc = ""
    if mcap <= 0 or shares <= 0:
        desc = "Market cap or shares are non-positive"
        valid = False
    elif eps and ni:
        product = eps * shares
        if abs(product - ni) > 0.1 * (abs(ni) + 1e-9):
            desc = f"eps*shares={product:.2f} != net_income={ni:.2f}"
            valid = False
        else:
            desc = "Valuation consistency OK"
    else:
        desc = "No eps/net_income for cross-check; positive base values OK"
    return {"valid": valid, "description": desc}