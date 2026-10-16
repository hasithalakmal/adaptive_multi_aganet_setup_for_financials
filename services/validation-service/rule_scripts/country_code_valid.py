import re
def process(*args):
    country = str(args[0]).strip() if len(args) > 0 else ""
    alpha2 = re.fullmatch(r"[A-Z]{2}", country)
    alpha3 = re.fullmatch(r"[A-Z]{3}", country)
    known = {"UNITED STATES", "USA", "GREAT BRITAIN", "GB", "UK", "GERMANY", "FRANCE", "INDIA", "CHINA", "JAPAN", "CANADA", "AUSTRALIA",
             "BRAZIL", "MEXICO", "SPAIN", "ITALY", "RUSSIA", "SOUTH AFRICA", "EGYPT", "ARAB EMIRATES", "SAUDI ARABIA",
             "KOREA", "THAILAND", "VIETNAM", "INDONESIA", "MALAYSIA", "PHILIPPINES", "NEW ZEALAND", "NORWAY", "SWEDEN", "DENMARK",
             "FINLAND", "POLAND", "AUSTRIA", "SWITZERLAND", "PORTUGAL", "GREECE", "IRELAND", "NETHERLANDS", "BELGIUM", "TURKEY",
             "ARGENTINA", "COLOMBIA", "PERU", "CHILE", "URUGUAY", "PARAGUAY", "COSTA RICA", "PANAMA", "ECUADOR", "VENEZUELA",
             "ISRAEL", "PAKISTAN", "BANGLADESH", "MYANMAR", "CAMBODIA", "NEPAL", "SRI LANKA", "SINGAPORE", "MONGOLIA",
             "KENYA", "GHANA", "NGA", "NIGERIA", "ETHIOPIA", "MOROCCO", "TUNISIA", "ALGERIA", "LIBYA", "SUDAN"}
    if alpha2 or alpha3 or country.upper() in known:
        return {"valid": True, "description": f"Country '{country}' is a valid ISO code or known country name"}
    return {"valid": False, "description": f"Country '{country}' is not a valid ISO 3166-1 code or known country name"}