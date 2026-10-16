def process(*args):
    net_income, eps_b, eps_d, shares_b, shares_d = args
    try:
        if shares_b==0 or shares_d==0:
            return {"valid":False,"description":"Shares cannot be zero"}
        calc_b = net_income/shares_b
        calc_d = net_income/shares_d
        tol = 1e-6
        if abs(calc_b-eps_b)/abs(eps_b) > tol:
            return {"valid":False,"description":"eps_basic mismatch"}
        if abs(calc_d-eps_d)/abs(eps_d) > tol:
            return {"valid":False,"description":"eps_diluted mismatch"}
        return {"valid":True,"description":"Valid"}
    except Exception as e:
        return {"valid":False,"description":str(e)}