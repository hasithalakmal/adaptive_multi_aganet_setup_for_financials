def process(*args):
    if len(args)==3:
        n,c,total=args
        valid=n+c==total
        desc=f"total_assets {'matches' if valid else 'does not match'} sum of non_current({n}) and current({c})"
    else:
        n,c=args[:2]
        total=n+c
        valid=True
        desc=f"computed total_assets={total} from non_current({n})+current({c})"
    return {"valid":valid,"description":desc}