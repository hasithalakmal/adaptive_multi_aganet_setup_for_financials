def process(*args):
    grossprofit,sales,grossmarginpct,netincome,netmarginpct=args
    try:
        grosscalc=grossprofit/sales
        netcalc=netincome/sales
        valid=abs(grosscalc-grossmarginpct)<1e-6 and abs(netcalc-netmarginpct)<1e-6
    except Exception:
        return {"valid":False,"description":"invalid inputs"}
    return {"valid":valid,"description":"" if valid else "mismatch"}