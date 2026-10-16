def process(*args):
    def process(
        exchange
    ):
        # Validate that the exchange code is a known stock exchange code
        known_exchanges = set(
            ["NYSE", "NASDAQ", "NYSEARCA", "CSE", "AMEX", "LSE", "TSE", "HKEX", "SSETC", "SSE", "SHG", "SZSE", "BSE", "NSE", "TOKYO", "OSE", "ASX", "NZX", "BOVESPA", "BME", "BVL", "IPO"]
        )
        if exchange in known_exchanges:
            return {"valid": True, "description": f"Exchange {exchange} is a known exchange code."}
        elif len(exchange) == 0:
            return {"valid": False, "description": "Exchange code is empty."}
        else:
            return {"valid": False, "description": f"Exchange {exchange} is not a recognized stock exchange code."}
    
    exchange = args[0]
    return process(exchange)
