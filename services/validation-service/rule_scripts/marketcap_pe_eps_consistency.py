def process(*args):
    try:
        marketcap, pe_ratio, netincome = args
        if any(v is None for v in (marketcap, pe_ratio, netincome)):
            return {"valid": False, "description": "Missing input values"}
        expected = pe_ratio * netincome
        if expected == 0:
            return {"valid": False, "description": "Expected value is zero"}
        rel_err = abs(marketcap - expected) / expected
        tolerance = 0.05  # 5%
        valid = rel_err <= tolerance
        desc = f"Relative error {rel_err:.2%}, tolerance {tolerance:.0%}" if not valid else "Within tolerance"
        return {"valid": valid, "description": desc}
    except Exception as e:
        return {"valid": False, "description": str(e)}