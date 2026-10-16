import re
def process(exchange):
    if not isinstance(exchange, str) or exchange == '' or not exchange.isalnum():
        return {"valid": False, "description": "Invalid exchange format"}
    return {"valid": True, "description": "Valid exchange identifier"}