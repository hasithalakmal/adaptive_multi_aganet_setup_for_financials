def process(*args):
    sales,grossprofit,operatingincome,netincome=args
    valid=(grossprofit<=sales and operatingincome<=grossprofit and netincome<=operatingincome)
    desc="All values non‑negative" if all(v>=0 for v in (sales,grossprofit,operatingincome,netincome)) else "Negative value detected"
    return {"valid":valid,"description":desc}