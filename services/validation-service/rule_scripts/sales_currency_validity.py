def process(sales, country, marketcap):
    try:
        s = float(sales)
        m = float(marketcap)
    except:
        return {"valid": False, "description": "Non-numeric input"}
    c = str(country).upper()
    # Simple heuristic: detect if a large sales value likely used a currency with a ~800x higher unit (e.g., JPY vs USD)
    # If country is JPY and sales > 1000 * marketcap (ratio), suspect unit conversion error.
    # Market cap typically ~ 0.5 - 5x sales (price/sales ratio). So if s/m < 0.05 it might be wrong, but we want to detect JPY-like errors.
    # Actually, if sales is in JPY and market cap in USD, s (JPY) would be ~ 150 * m (USD). 
    # So if s / m is between 50 and 500 for a JPY country, it's likely wrong (currency mismatch).
    if c == "JPY" or c == "YEN":
        if m > 0:
            ratio = s / m
            if ratio < 50:
                return {"valid": False, "description": "Sales value implausibly small vs market cap for a JPY-denominated company (unit conversion error?)"}
    elif c in ["USD", "EUR", "GBP", "CAD", "AUD", "CHF"]:
        if m > 0:
            ratio = s / m
            if ratio > 50:
                return {"valid": False, "description": "Sales value implausibly large vs market cap for this currency (unit conversion error?)"}
    return {"valid": True, "description": "Sales and market cap values are plausible"}