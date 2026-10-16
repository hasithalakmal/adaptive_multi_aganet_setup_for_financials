import pandas as pd

def process(eps, pe):
    """Validate that pe is NULL (NaN) or undefined if eps < 0."""
    if pd.isna(eps):
        valid = True
    elif eps < 0 and not pd.isna(pe):
        valid = False
    else:
        valid = True
    return {
        "valid": valid,
        "description": (
            "PE is undefined when EPS is negative; expected NULL. "
            if not valid else
            "Consistent: EPS negative implies PE NULL.")
    }