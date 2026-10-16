def process(*args):
    eps, net, shares = args
    try:
        eps=float(eps); net=float(net); shares=float(shares)
        if shares==0: return {"valid":False,"description":"shares zero"}
        calc=net/shares
        valid=abs(eps-calc)/calc<1e-6
        return {"valid":valid,"description":"ok" if valid else f"expected {calc:.6f}"}
    except Exception as e:
        return {"valid":False,"description":str(e)}