import pandas as pd

def process(*args):
    components, total = args[:6], args[6]
    valid = all(not na for na in [bool(pd.isna(x)) for x in (components + (total,))])
    if valid:
        total_sum = sum(components)
        valid = abs(total_sum - total) <= 1e-9
    desc = "Validation passed" if valid else "Sum of components does not equal total"
    return {"valid": valid, "description": desc}
