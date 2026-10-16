import re
def process(*args):
    nation = args[0]
    if not isinstance(nation, str):
        return {"outputs": {"nation": None}}
    s = nation.strip().upper()
    # If already 2 uppercase chars, return as is
    if len(s) == 2 and re.match(r'^[A-Z]{2}$', s):
        return {"outputs": {"nation": s}}
    # Common 3-letter maps
    m = {"USA": "US", "UK": "GB", "GB": "GB", "FR": "FR", "DE": "DE", "JP": "JP", "CN": "CN", "IN": "IN", "BR": "BR", "CA": "CA"}
    if s in m:
        return {"outputs": {"nation": m[s]}}
    # If 3 chars, strip last char (rough heuristic)
    if len(s) == 3 and s.isalpha():
        return {"outputs": {"nation": s[:2]}}
    # If longer, take first 2 alpha chars
    alpha2 = ''.join(ch for ch in s if ch.isalpha())[:2].upper()
    return {"outputs": {"nation": alpha2 if len(alpha2) == 2 else None}}