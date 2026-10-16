import re
def process(*args):
    reporting_period=args[0] if args else None
    ok=False;desc=""
    if isinstance(reporting_period,str):
        if re.fullmatch(r"\d{4}-\d{2}-\d{2}",reporting_period):
            ok=True
        elif re.fullmatch(r"\d{6}",reporting_period):
            ok=True
    desc="Valid" if ok else "Invalid reporting_period format"
    return {"valid":ok,"description":desc}