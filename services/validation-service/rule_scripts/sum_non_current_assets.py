def process(*args):
    if len(args)!=7:
        return {"valid":False,"description":"incorrect number of arguments"}
    fixed_assets,intangible_assets,right_of_use_assets,investment_properties,investments_in_associates,other_non_current_assets,total=args
    try:
        s=sum(map(float,[fixed_assets,intangible_assets,right_of_use_assets,investment_properties,investments_in_associates,other_non_current_assets]))
    except Exception:
        return {"valid":False,"description":"non numeric value"}
    if abs(s-total)<1e-6:
        return {"valid":True,"description":""}
    return {"valid":False,"description":"total does not match sum"}