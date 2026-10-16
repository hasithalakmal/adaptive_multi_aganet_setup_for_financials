def process(index):
    supported = {"NASDAQ","NYSE","DOW"}
    if index in supported:
        return {"valid":True,"description":"Index is supported."}
    else:
        return {"valid":False,"description":f"Index '{index}' not supported."}
