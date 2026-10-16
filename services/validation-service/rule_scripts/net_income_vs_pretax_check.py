def process(*args):
    net, pretax = args
    try:
        valid = float(net) <= float(pretax)
    except Exception:
        return {"valid":False,"description":"Invalid numeric inputs"}
    desc = "net_income_m_usd is not greater than pretax_income_m_usd" if valid else "net_income_m_usd exceeds pretax_income_m_usd"
    return {"valid":valid,"description":desc}