def process(total_assets_m_usd, total_liabilities_m_usd, equity_m_usd):
    try:
        computed = total_assets_m_usd - total_liabilities_m_usd
        diff = abs(computed - equity_m_usd)
        tolerance = max(0.1 * abs(equity_m_usd), 1.0)
        valid = diff <= tolerance
        desc = f"Equity check: |{equity_m_usd} - ({total_assets_m_usd} - {total_liabilities_m_usd})| = {diff:.4f} <= {tolerance:.4f}"
        return {"valid": valid, "description": desc}
    except (TypeError, ValueError):
        return {"valid": False, "description": "Invalid input types"}
