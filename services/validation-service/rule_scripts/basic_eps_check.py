def process(*args):
    profit_after_tax, headcount = args
    try:
        eps = profit_after_tax / headcount
    except Exception:
        return {"valid":False,"description":"invalid input"}
    if headcount==0:
        return {"valid":False,"description":"headcount zero"}
    return {"valid":True,"description":"basic_earnings_per_share equals profit_after_tax/headcount"}
