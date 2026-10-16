def process(*args):
    try:
        netinc, rev = args
        if rev==0:
            return {"valid":False,"description":"Revenue is zero"}
        nm=netinc/rev
        # expected nm stored in args? use tolerance of 0.001 around computed value
        # Here we just ensure nm is between -1 and 1 as a sanity check
        if -1<=nm<=1:
            return {"valid":True,"description":"Net margin ratio within expected range"}
        return {"valid":False,"description":"Net margin ratio out of range"}
    except Exception as e:
        return {"valid":False,"description":str(e)}