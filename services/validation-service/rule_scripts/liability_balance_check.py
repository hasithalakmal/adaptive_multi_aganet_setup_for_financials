def process(total_liabilities_m_usd, current_liabilities_m_usd):
    try:
        total = float(total_liabilities_m_usd)
        current = float(current_liabilities_m_usd)
        valid = total >= current
        desc = f"Total Liabilities ({total_m_usd}) {'>=' if valid else '<'} Current Liabilities ({current_m_usd})"
        return {"valid": valid, "description": desc}
    except (TypeError, ValueError):
        return {"valid": False, "description": "Invalid numeric input"}