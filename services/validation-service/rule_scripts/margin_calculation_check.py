def process(*args):
    gm_pct, gp, sales, nm_pct, ni = args
    tol = 1e-4
    try:
        exp_gm = gp / sales if sales else None
        exp_nm = ni / sales if sales else None
        valid_gm = exp_gm is not None and abs(gm_pct - exp_gm) <= tol
        valid_nm = exp_nm is not None and abs(nm_pct - exp_nm) <= tol
        valid = valid_gm and valid_nm
        desc = 'All margins match' if valid else f'Gross margin valid: {valid_gm}, Net margin valid: {valid_nm}'
    except Exception as e:
        valid = False
        desc = f'Error during validation: {e}'
    return {"valid": valid, "description": desc}
