def process(longterm_debt_m_usd, shortterm_debt_m_usd, total_debt_m_usd):
    try:
        expected = float(longterm_debt_m_usd) + float(shortterm_debt_m_usd)
        actual = float(total_debt_m_usd)
        tolerance = 0.01
        valid = abs(expected - actual) <= tolerance
        description = f"Total Debt ({actual}) equals Long-Term Debt ({longterm_debt_m_usd}) plus Short-Term Debt ({shortterm_debt_m_usd})" if valid else f"Mismatch: Expected Total Debt {expected:.2f}, got {actual:.2f}"
        return {"valid": valid, "description": description}
    except (TypeError, ValueError):
        return {"valid": False, "description": "Invalid input: could not convert values to float"}