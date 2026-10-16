def process(*args):
    try:
        receivables, current = args
        if not isinstance(receivables,(int,float)) or not isinstance(current,(int,float)):
            return {"valid":False,"description":"Inputs must be numeric"}
        if receivables<=current:
            return {"valid":True,"description":"Receivables are within current assets"}
        return {"valid":False,"description":"Receivables exceed current assets"}
    except Exception as e:
        return {"valid":False,"description":str(e)}