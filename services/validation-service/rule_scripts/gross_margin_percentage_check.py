def process(*args):
    gp, rev = args[:2]
    try:
        gp = float(gp); rev = float(rev)
        if rev==0:
            return {"valid":False,"description":"Revenue cannot be zero"}
        perc = (gp/rev)*100
        valid = 0<=perc<=100
        desc = f"Gross margin {perc:.2f}% {'is within' if valid else 'is outside'} 0-100% range"
        return {"valid":valid,"description":desc}
    except Exception as e:
        return {"valid":False,"description":str(e)}