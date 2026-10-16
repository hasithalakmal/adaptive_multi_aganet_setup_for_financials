import math

def process(sales, grossprofit, operatingincome, ebitda, netincome):
    def valid_num(v):
        return v is not None and not (isinstance(v, float) and math.isnan(v))
    nums_ok = all(valid_num(v) for v in (sales, grossprofit, operatingincome, ebitda, netincome))
    if not nums_ok:
        return {"valid": False, "description": "Missing or invalid numerical values"}
    checks = [
        (sales >= grossprofit, "sales >= grossprofit"),
        (grossprofit >= operatingincome, "grossprofit >= operatingincome"),
        (ebitda >= operatingincome, "ebitda >= operatingincome"),
        (operatingincome >= netincome, "operatingincome >= netincome")
    ]
    failed = [desc for cond, desc in checks if not cond]
    if failed:
        return {"valid": False, "description": "; ".join(failed) + " failed"}
    return {"valid": True, "description": "Income hierarchy constraints satisfied"}