def process(*args):
    try:
        pe=args[0]
        val=float(pe)
        ok=0<=val<=500
        return {"valid":ok,"description":f"PE {val} is {'within' if ok else 'out of'} range 0-500"}
    except Exception as e:
        return {"valid":False,"description":str(e)}