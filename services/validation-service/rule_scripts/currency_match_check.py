def process(*args):
    country, currency = args[:2]
    mapping = {
        "US": "USD", "USA": "USD", "United States": "USD",
        "GB": "GBP", "UK": "GBP", "United Kingdom": "GBP",
        "JP": "JPY", "Japan": "JPY",
        "EU": "EUR", "Germany": "EUR", "France": "EUR",
        "CA": "CAD", "Canada": "CAD",
        "AU": "AUD", "Australia": "AUD",
        "IN": "INR", "India": "INR",
        "CH": "CHF", "Switzerland": "CHF",
        "CN": "CNY", "China": "CNY",
        "KR": "KRW", "South Korea": "KRW"
    }
    expected = mapping.get(str(country).strip())
    if expected is None:
        return {"valid": False, "description": f"Country '{country}' not recognized"}
    is_valid = str(currency).strip().upper() == expected
    desc = "Currency matches country" if is_valid else f"Expected {expected}, got {currency}"
    return {"valid": is_valid, "description": desc}