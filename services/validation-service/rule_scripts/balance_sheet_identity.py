def process(total_assets, total_liabilities, shareholders_equity, minority_interest):
    try:
        values = [float(x) for x in [total_assets, total_liabilities, shareholders_equity, minority_interest]]
        if any((v is None) for v in values):
            valid = False
        else:
            right_side = values[1] + values[2] + values[3]
            valid = abs(values[0] - right_side) < 1e-6
        desc = f"total_assets={values[0]} vs liabilities+equity+minority={values[1]+values[2]+values[3]}"
        return {"valid": valid, "description": desc}
    except Exception as e:
        return {"valid": False, "description": f"Error: {e}"}