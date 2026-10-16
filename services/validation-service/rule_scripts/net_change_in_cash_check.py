def process(*args):
    net_change_in_cash, cash_from_operations, cash_from_investments, cash_from_financing = args
    try:
        net=float(net_change_in_cash)
        ops=float(cash_from_operations)
        inv=float(cash_from_investments)
        fin=float(cash_from_financing)
    except Exception:
        return {"valid":False,"description":"non-numeric input"}
    diff=abs(net-(ops+inv+fin))
    if diff<1e-6:
        return {"valid":True,"description":"valid"}
    else:
        return {"valid":False,"description":f"Expected sum {ops+inv+fin} but got {net}"}
