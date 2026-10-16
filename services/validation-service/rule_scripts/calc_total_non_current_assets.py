def process(fixed_assets, intangible_assets, right_of_use_assets, investment_properties, investments_in_associates, other_non_current_assets, total_non_current_assets):
    try:
        total = sum(filter(lambda x: x is not None, [fixed_assets, intangible_assets, right_of_use_assets, investment_properties, investments_in_associates, other_non_current_assets]))
        valid = abs(total - total_non_current_assets) < 1e-2
        return {"valid": valid, "description": "Total non-current assets match sum of components" if valid else "Mismatch in total non-current assets"}
    except (TypeError, ValueError):
        return {"valid": False, "description": "Invalid input data"}