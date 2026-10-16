def process(*args):
    exchange, country = args
    # simple mapping of common exchanges to countries
    mapping = {
        "US": {"nyse", "nasdaq", "amex"},
        "UK": {"lse", "ftse"},
        "JP": {"tse", "tokyo"},
        "DE": {"fse", "frankfurt"},
        "CN": {"sse", "shanghai"},
    }
    exch = str(exchange).strip().lower()
    cnt = str(country).strip().upper()
    valid = cnt in mapping and exch in mapping[cnt]
    desc = "Exchange matches country" if valid else f"Exchange '{exchange}' not valid for country '{country}'"
    return {"valid": valid, "description": desc}