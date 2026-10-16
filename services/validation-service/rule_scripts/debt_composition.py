def process(longterm_debt_m_usd, shortterm_debt_m_usd, total_liabilities_m_usd):
    longterm = float(longterm_debt_m_usd) if longterm_debt_m_usd is not None else 0
    shortterm = float(shortterm_debt_m_usd) if shortterm_debt_m_usd is not None else 0
    total = float(total_liabilities_m_usd) if total_liabilities_m_usd is not None else 0
    if total == 0 or longterm < 0 or shortterm < 0:
        valid = False
        description = "Invalid zero or negative input values."
    else:
        total_debt = longterm + shortterm
        valid = total_debt <= total
        description = f"Total debt {total_debt} is {'less than or equal to' if valid else 'greater than'} total liabilities {total}."
    return {'valid': valid, 'description': description}
