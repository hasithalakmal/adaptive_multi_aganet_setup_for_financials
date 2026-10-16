def process(equity_m_usd, total_assets_m_usd, total_liabilities_m_usd):
    try:
        tolerated_diff = 0.5
        actual_diff = abs(equity_m_usd - (total_assets_m_usd - total_liabilities_m_usd))
        valid = actual_diff <= tolerated_diff
        return {
            "valid": valid,
            "description": f"Equity ({equity_m_usd:.1f}) vs Assets-Liabilities ({total_assets_m_usd - total_liabilities_m_usd:.1f}), diff={actual_diff:.3f}"
        }
    except Exception as e:
        return {
            "valid": False,
            "description": f"Error during validation: {e}"
        }