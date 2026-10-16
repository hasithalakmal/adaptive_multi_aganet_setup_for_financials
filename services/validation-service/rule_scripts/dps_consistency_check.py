def process(*args):
    try:
        dps, net_income, shares = args
        if shares==0:
            return {"valid":False,"description":"Shares cannot be zero"}
        expected = net_income/shares
        # allow small rounding differences
        if abs(dps-expected)<=max(0.01*abs(expected),0.01):
            return {"valid":True,"description":"dps consistent with net income and shares"}
        return {"valid":False,"description":f"dps ({dps}) differs from expected ({expected:.2f})"}
    except Exception as e:
        return {"valid":False,"description":str(e)}