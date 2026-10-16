def process(*args):
    try:
        dividends, net, shares = args
        if shares == 0:
            return {"valid": False, "description": "shares_outstanding_m is zero"}
        net_per_share = net / shares
        if dividends <= net_per_share:
            return {"valid": True, "description": "dividends less than or equal to net income per share"}
        else:
            return {"valid": False, "description": "dividends exceed net income per share"}
    except Exception as e:
        return {"valid": False, "description": f"error: {e}"}
