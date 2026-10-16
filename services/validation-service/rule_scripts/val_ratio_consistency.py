def process(pe_ratio, pb_ratio, ps_ratio, netincome, marketcap):
    errors = []
    if pe_ratio is not None and pe_ratio < 0:
        errors.append('P/E must be non-negative')
    if netincome is not None and netincome > 0 and pe_ratio is not None and pe_ratio <= 0:
        errors.append('P/E must be positive when earnings are positive')
    if pb_ratio is not None and pb_ratio <= 0:
        errors.append('P/B must be positive for standard equity')
    if ps_ratio is not None and ps_ratio <= 0:
        errors.append('P/S must be positive for standard equity')
    return {"valid": len(errors) == 0, "description": "; ".join(errors) if errors else "No consistency errors detected"}