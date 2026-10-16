def process(*args):
    gross, op_exp, ebit = args
    try:
        g=float(gross)
        o=float(op_exp)
        e=float(ebit)
        diff=g-o
        valid=abs(diff-e)<1e-6
        desc='EBIT matches gross-profit minus operating expenses' if valid else f"EBIT mismatch: expected {diff} but got {e}"
    except Exception as exc:
        valid=False
        desc=f"Error: {exc}"
    return {'valid':valid,'description':desc}