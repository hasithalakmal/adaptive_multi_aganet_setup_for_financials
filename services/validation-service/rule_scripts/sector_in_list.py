def process(*args):
    sector=args[0]
    allowed={"Technology","Healthcare","Finance","Education","Energy"}
    valid=sector in allowed
    desc="Sector is valid." if valid else f"Sector '{sector}' not in allowed list."
    return {"valid":valid,"description":desc}
