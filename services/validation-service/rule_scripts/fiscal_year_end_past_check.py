def process(*args):
    import pandas as pd
    fiscal_year_end=args[0]
    try:
        dt=pd.to_datetime(fiscal_year_end, errors='raise', dayfirst=True)
    except Exception:
        return{"valid":False,"description":"Invalid date format"}
    if dt>pd.Timestamp.utcnow():
        return{"valid":False,"description":"Fiscal year end in future"}
    return{"valid":True,"description":"Fiscal year end is valid"}