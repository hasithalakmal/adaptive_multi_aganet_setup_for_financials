def process(*args):
    try:
        gp, op, eb = args
        # assume depreciation_and_amortization is zero if not provided
        expected = gp - op
        ok = abs(eb - expected) < 1e-2
        return {"valid": ok, "description": f"ebitda_usd_m {'matches' if ok else 'does not match'} expected {expected:.2f}"}
    except Exception as e:
        return {"valid": False, "description": str(e)}