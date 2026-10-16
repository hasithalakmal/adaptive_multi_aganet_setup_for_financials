def process(long_term_borrowings, deferred_tax_liabilities, other_non_current_liabilities, total_non_current_liabilities):
    components = [long_term_borrowings, deferred_tax_liabilities, other_non_current_liabilities]
    total = total_non_current_liabilities
    valid = True
    description = ""
    if any(c is None for c in components) or total is None:
        valid = False
        description = "Missing required fields"
    else:
        component_sum = sum(components)
        if abs(component_sum - total) > 0.01:
            valid = False
            description = "Components sum {} does not match total {}".format(component_sum, total)
        else:
            description = "Components sum matches total non-current liabilities"
    return {"valid": valid, "description": description}