import pandas as pd

def process(*args):
    op, gp, eb = args
    # treat missing values as not applicable
    if pd.isnull(op) or pd.isnull(gp):
        return {"valid": False, "description": "operating_income or gross_profit is missing"}
    msgs=[]
    if op>gp:
        msgs.append("operating_income exceeds gross_profit")
    if not pd.isnull(eb) and op<eb:
        msgs.append("operating_income below ebitda")
    if msgs:
        return {"valid": False, "description": ", ".join(msgs)}
    return {"valid": True, "description": "operating_income within expected range"}