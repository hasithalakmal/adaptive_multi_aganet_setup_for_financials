def process(current_assets_usd_m, total_assets_usd_m, current_liabilities_usd_m, total_liabilities_usd_m):
    try:
        ca, ta, cl, tl = (float(current_assets_usd_m), float(total_assets_usd_m),
                          float(current_liabilities_usd_m), float(total_liabilities_usd_m))
        if all(v == v for v in (ca, ta, cl, tl)):
            valid = (ca <= ta) and (cl <= tl)
            desc = ("Current Assets <= Total Assets and Current Liabilities <= Total Liabilities. "
                     f"{ca} <= {ta}: {ca <= ta}, {cl} <= {tl}: {cl <= tl}")
        else:
            valid = False
            desc = "Input fields contain NaN values."
    except (TypeError, ValueError):
        valid = False
        desc = "Input fields are not numeric."
    return {"valid": valid, "description": desc}