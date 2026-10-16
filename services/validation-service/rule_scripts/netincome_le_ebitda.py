def process(*args):
    try:
        net, ebit = float(args[0]), float(args[1])
        if net <= ebit:
            return {"valid":True,"description":"netincome <= ebitda"}
        else:
            return {"valid":False,"description":"netincome exceeds ebitda"}
    except Exception as e:
        return {"valid":False,"description":"invalid input: %s"%e}