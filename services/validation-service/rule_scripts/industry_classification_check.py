def process(*args):
    val = args[0] if args else None
    ok = False
    desc = ''
    if isinstance(val,str):
        s = val.strip()
        # NAICS: 2-6 digit numeric code
        if s.isdigit() and 2<=len(s)<=6:
            ok=True
        # GICS: 2-4 letter sector code (e.g., 'EN' for Energy)
        elif s.isalpha() and s.isupper() and 2<=len(s)<=4:
            ok=True
    desc = 'Valid industry classification' if ok else 'Invalid industry classification'
    return {'valid': ok, 'description': desc}
