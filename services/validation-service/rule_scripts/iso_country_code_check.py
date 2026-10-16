import re
def process(country_iso):
    try:
        code = str(country_iso).strip().upper()
        valid = bool(re.fullmatch(r'[A-Z]{2}', code))
        if valid:
            # Spot check a few common ones to avoid false positives
            expected = {'US', 'GB', 'DE', 'FR', 'JP', 'CN', 'IN', 'BR', 'AU', 'CA'}
            if code in expected:
                desc = "Valid ISO 3166-1 code"
            else:
                desc = "Likely valid ISO 3166-1 format"
            return {"valid": True, "description": desc}
        else:
            return {"valid": False, "description": "Must be a 2-character uppercase string"}
    except Exception:
        return {"valid": False, "description": "Input is not a valid 2-character ISO code"}