def process(sector):
    if sector is None:
        return {"outputs": {"sector": None}}
    return {"outputs": {"sector": str(sector).strip().upper()}}