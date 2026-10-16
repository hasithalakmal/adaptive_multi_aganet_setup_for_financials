def process(*args):
    try:
        marketcap, eps, pe = args
        if eps==0:
            return {"valid":False,"description":"EPS is zero, cannot compute PE."}
        expected = marketcap/eps  # shares_outstanding placeholder omitted
        tol = 0.05*expected  # 5% tolerance
        if abs(pe-expected)<=tol:
            return {"valid":True,"description":"PE ratio within tolerance."}
        else:
            return {"valid":False,"description":f"PE ratio {pe} deviates from expected {expected:.2f}."}
    except Exception as e:
        return {"valid":False,"description":str(e)}