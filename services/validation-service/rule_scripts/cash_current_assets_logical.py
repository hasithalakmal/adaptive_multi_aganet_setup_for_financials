def process(cash, current_assets):
    valid = cash is not None and current_assets is not None and cash <= current_assets
    return {
        "valid": valid,
        "description": "Cash and Cash Equivalents must not exceed Total Current Assets."
    }