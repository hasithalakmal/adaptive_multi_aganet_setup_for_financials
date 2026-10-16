def process(country_iso):
    if not isinstance(country_iso, str):
        return {"outputs": {"country_iso": country_iso}}
    code = country_iso.strip().upper()
    if len(code) != 2 or not code.isalpha():
        return {"outputs": {"country_iso": country_iso}}
    return {"outputs": {"country_iso": code}}