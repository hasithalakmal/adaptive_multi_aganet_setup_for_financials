def process(sales, grossprofit, grossmarginpct):
    try:
        sales=float(sales); grossprofit=float(grossprofit); grossmarginpct=float(grossmarginpct)
    except Exception:
        return {"valid":False,"description":"non-numeric inputs"}
    expected=sales*grossmarginpct/100
    diff=abs(grossprofit-expected)
    if diff<=0.01:
        return {"valid":True,"description":"grossprofit matches sales and grossmarginpct"}
    else:
        return {"valid":False,"description":f"expected {expected:.2f}, got {grossprofit:.2f}"}
