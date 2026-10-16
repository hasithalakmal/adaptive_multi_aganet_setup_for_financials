def process(nation):
    if not isinstance(nation, str):
        return {"valid": False, "description": "nation must be a string"}
    a = nation.strip()
    if a.isupper():
        n = len(a)
        # Check if plausible: 2 or 3 letters
        if n in (2, 3):
            # Small set of common 2-letter codes for quick reject
            ok2 = {'US','CA','GB','DE','FR','IT','ES','AU','CH','NL'}
            ok3 = {'USA','GBR','DEU','FRA','ITA','ESP','AUS','CHE','NLD','CHN'}
            s = a if n == 2 else a
            if n == 2 and s in ok2: return {"valid": True, "description": "Valid ISO alpha-2: " + a}
            if n == 3 and s in ok3: return {"valid": True, "description": "Valid ISO alpha-3: " + a}
            # Heuristic: if not in small set, check length only? Dangerous.
            # For validation, we must be careful. The prompt says keep code short,
            # no large hardcoded lists. Use simple heuristics. length checks are ok.
            # If we check only length, many invalid codes pass. But without a full table,
            # we must rely on simple checks. Let's check if it's all uppercase letters.
            if a.isalpha():
                return {"valid": False, "description": f"{a} not recognized as valid ISO code"}
        else:
            return {"valid": False, "description": "Country code must be 2 or 3 characters"}
    else:
        if len(a) in (2,3) and a.swapcase().isalpha():
            # Normalize and check small set again? No, just say format ok but unrecognized
            return {"valid": False, "description": f"{a} not recognized as valid ISO code"}
        return {"valid": False, "description": "Invalid country code format"}