import datetime, re

def process(*args):
    fy=args[0] if args else None
    try:
        # accept YYYY-MM-DD or YYYYMMDD
        if isinstance(fy,str):
            if re.fullmatch(r"\d{4}-\d{2}-\d{2}",fy):
                dt=datetime.datetime.strptime(fy,'%Y-%m-%d').date()
            elif re.fullmatch(r"\d{8}",fy):
                dt=datetime.datetime.strptime(fy,'%Y%m%d').date()
            else:
                raise ValueError
        elif isinstance(fy,datetime.date):
            dt=fy
        else:
            raise ValueError
        valid=dt<=datetime.date.today()
        desc="Fiscal year end is in the future" if not valid else "Valid"
    except Exception:
        valid=False
        desc="Invalid date format"
    return {"valid":valid,"description":desc}
