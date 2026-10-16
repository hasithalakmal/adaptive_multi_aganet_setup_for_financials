def process(profit_after_tax, basic_earnings_per_share):
    try:
        pat = float(profit_after_tax) if profit_after_tax is not None else 0.0
        eps = float(basic_earnings_per_share) if basic_earnings_per_share is not None else 0.0
        if pat > 0:
            valid = eps > 0
        elif pat == 0:
            valid = eps <= 0
        else:
            valid = eps <= 0
        description = f"PAT: {pat}, EPS: {eps}"
    except Exception:
        valid = False
        description = "Invalid input values"
    return {"valid": valid, "description": description}
