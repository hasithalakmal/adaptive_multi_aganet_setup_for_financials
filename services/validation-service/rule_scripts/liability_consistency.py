def process(current_liabilities_m_usd, total_liabilities_m_usd):
    try:
        cl = float(current_liabilities_m_usd)
        tl = float(total_liabilities_m_usd)
        valid = cl <= tl
        desc = f"Current Liabilities ({cl}) <= Total Liabilities ({tl}): {'PASS' if valid else 'FAIL'}"
        return {"valid": valid, "description": desc}
    except (ValueError, TypeError):
        return {"valid": False, "description": "Invalid input: non-numeric values provided"}
