def process(*args):
    total_liab, ltd, std = args[0] or 0, args[1] or 0, args[2] or 0
    sum_debt = ltd + std
    valid = sum_debt <= total_liab
    return {"valid": valid, "description": f"Long Term Debt ({ltd}) + Short Term Debt ({std}) = {sum_debt} <= Total Liabilities ({total_liab})"}