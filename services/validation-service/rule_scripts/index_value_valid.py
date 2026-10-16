def process(index):
    
    valid_indices = ["S&P 500", "Dow Jones", "Nasdaq", "Russell 2000", "FTSE 100", "DAX", "Nikkei 225", "S&P/TSX Composite"]
    
    if index in valid_indices:
        return {"valid": True, "description": f"{index} is a recognized index"}
    
    return {"valid": False, "description": f"{index} is not a recognized index"}