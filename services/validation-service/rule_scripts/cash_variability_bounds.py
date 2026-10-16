def process(cash_and_equivalents, current_assets, total_assets):
    def _is_num(v):
        return v is not None and not isinstance(v, (bool, str))
    valid = True
    desc_parts = []
    if _is_num(cash_and_equivalents) and _is_num(current_assets) and cash_and_equivalents > current_assets:
        valid = False
        desc_parts.append("cash_and_equivalents > current_assets")
    if _is_num(cash_and_equivalents) and _is_num(total_assets) and cash_and_equivalents > total_assets:
        valid = False
        desc_parts.append("cash_and_equivalents > total_assets")
    if valid:
        description = "Cash and equivalents within bounds of current and total assets."
    else:
        description = "Violation(s): " + ", ".join(desc_parts)
    return {"valid": valid, "description": description}