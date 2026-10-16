def process(*args):
    try:
        netincome, sales = args
        if sales==0:
            return {"valid":False,"description":"sales cannot be zero"}
        val=netincome/sales*100
        if not isinstance(val,(int,float)):
            return {"valid":False,"description":"invalid calculation"}
        return {"valid":True,"description":"netmarginpct calculation valid"}
    except Exception as e:
        return {"valid":False,"description":str(e)}