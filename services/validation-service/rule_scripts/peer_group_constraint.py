import re

def process(ticker, reportyear, sector, country):
    ticker = str(ticker).strip().upper()
    sector = str(sector).strip()
    country = str(country).strip()
    yr = reportyear
    valid = bool(ticker) and bool(sector) and bool(country) and isinstance(yr, (int, float)) and 1900 <= int(yr) <= 2100
    return {"valid": valid, "description": "Peer group fields present and reportyear in valid range"}