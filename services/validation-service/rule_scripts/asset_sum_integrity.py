def process(fixed_assets, intangible_assets, right_of_use_assets, investment_properties, investments_in_associates, other_non_current_assets, total_non_current_assets):
    values = [fixed_assets, intangible_assets, right_of_use_assets, investment_properties, investments_in_associates, other_non_current_assets]
    try:
        calc = sum(float(v) if v is not None else 0.0 for v in values)
        total = float(total_non_current_assets) if total_non_current_assets is not None else 0.0
        valid = abs(calc - total) < 1e-6
        desc = "Sum of components equals total" if valid else f"Mismatch: calculated={calc}, reported={total}"
    except Exception as e:
        valid = False
        desc = f"Error: {e}"
    return {"valid": valid, "description": desc}