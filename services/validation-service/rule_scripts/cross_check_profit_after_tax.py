def process(*args):
    pbt, tc, pat = args
    expected = pbt - tc
    valid = abs(expected - pat) < 0.01
    return {"valid": valid, "description": f"Expected profit_after_tax = {pbt} - {tc} = {expected}, got {pat}"}