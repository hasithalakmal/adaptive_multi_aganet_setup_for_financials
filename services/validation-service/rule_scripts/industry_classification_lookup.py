def process(*args):
    ic=args[0] if args else None
    valid=False;desc=""
    if isinstance(ic,str):
        ic=ic.strip().upper()
        # simple heuristics: NAICS 2-6 digits, GICS 2-4 digits with optional dot
        import re
        if re.fullmatch(r"\d{2,6}",ic):
            valid=True;desc="Valid NAICS code"
        elif re.fullmatch(r"\d{2}\.\d{2}",ic) or re.fullmatch(r"\d{4}",ic):
            valid=True;desc="Valid GICS code"
        else:
            desc="Unrecognized format"
    else:
        desc="Not a string"
    return {"valid":valid,"description":desc}