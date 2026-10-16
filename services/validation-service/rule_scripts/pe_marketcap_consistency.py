def process(*args):
    marketcap, pe_ratio, netincome = args
    try:
        expected = pe_ratio * netincome
        if expected == 0:
            valid = marketcap == 0
        else:
            rel_err = abs(marketcap - expected) / expected
            valid = rel_err <= 0.05
        desc = f"marketcap {'matches' if valid else 'differs from'} pe_ratio*netincome (tolerance 5%)"
    except Exception as e:
        valid = False
        desc = f"error: {e}"
    return {"valid": valid, "description": desc}