def process(cash_m_usd, current_assets_m_usd):
    try:
        cash = float(cash_m_usd)
        ca = float(current_assets_m_usd)
        valid = cash <= ca
        if valid:
            desc = f"Cash ({cash_m_usd}M USD) is less than or equal to Current Assets ({current_assets_m_usd}M USD)."
        else:
            desc = f"Cash ({cash_m_usd}M USD) exceeds Current Assets ({current_assets_m_usd}M USD)."
        return {"valid": valid, "description": desc}
    except (ValueError, TypeError):
        return {"valid": False, "description": "Invalid input: unable to convert cash_m_usd or current_assets_m_usd to numeric values."}