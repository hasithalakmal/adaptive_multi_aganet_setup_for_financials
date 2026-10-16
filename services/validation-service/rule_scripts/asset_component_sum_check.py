def process(total_assets_m_usd, current_assets_m_usd, inventory_m_usd, receivables_m_usd, cash_m_usd):
    try:
        ta = float(total_assets_m_usd) if total_assets_m_usd is not None else 0.0
        ca = float(current_assets_m_usd) if current_assets_m_usd is not None else 0.0
        inv = float(inventory_m_usd) if inventory_m_usd is not None else 0.0
        rec = float(receivables_m_usd) if receivables_m_usd is not None else 0.0
        cash = float(cash_m_usd) if cash_m_usd is not None else 0.0
        cond1 = ta >= ca
        cond2 = ca >= (inv + rec + cash)
        valid = cond1 and cond2
        desc = "Components satisfy total_assets >= current_assets and current_assets >= inventory + receivables + cash"
        return {"valid": valid, "description": desc}
    except (ValueError, TypeError) as e:
        return {"valid": False, "description": f"Validation error: {e}"}