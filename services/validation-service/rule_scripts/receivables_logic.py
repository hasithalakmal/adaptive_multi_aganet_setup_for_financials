def process(*args):
    receivables_m_usd = args[0]
    if receivables_m_usd is None:
        return {"valid": False, "description": "receivables_m_usd is None"}
    if not isinstance(receivables_m_usd, (int, float)):
        return {"valid": False, "description": f"receivables_m_usd is not a number: {receivables_m_usd}"}
    if receivables_m_usd < 0:
        return {"valid": False, "description": f"receivables_m_usd is negative: {receivables_m_usd}"}
    return {"valid": True, "description": "Receivables is non-negative"}