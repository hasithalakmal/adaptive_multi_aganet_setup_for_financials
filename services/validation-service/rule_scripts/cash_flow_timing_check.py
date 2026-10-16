import re
def process(cash_from_operations, cash_from_investments, cash_from_financing, net_change_in_cash):
    def val(x):
        if isinstance(x,(int,float)): return float(x)
        if x is None: return 0.0
        try: return float(float(str(x).replace('&','').replace(',','').strip()))
        except: return 0.0
    a,b,c,d = val(cash_from_operations), val(cash_from_investments), val(cash_from_financing), val(net_change_in_cash)
    expected = a + b + c
    valid = abs(expected - d) <= 0.01
    return {"valid": valid, "description": f"Sum of OCF/ICF/FCF ({a:.2f}+{b:.2f}+{c:.2f}={expected:.2f}) compared to reported net change in cash {d:.2f}"}