def process(*args):
    profit_after_tax, headcount, basic_earnings_per_share = args
    try:
        expected = profit_after_tax / headcount if headcount else None
    except Exception:
        expected = None
    valid = expected is not None and abs(expected - basic_earnings_per_share) < 1e-6
    return {"valid": valid, "description": "EPS matches profit after tax divided by headcount."}