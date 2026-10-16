def process(*args):
    net_change, operations, investments, financing = args
    try:
        net_change = float(net_change)
        operations = float(operations)
        investments = float(investments)
        financing = float(financing)
        expected = operations + investments + financing
        valid = abs(net_change - expected) < 0.01
        description = f"Net change in cash {net_change} {'equals' if valid else 'does not equal'} sum of operations {operations}, investments {investments}, and financing {financing} (expected {expected})"
        return {"valid": valid, "description": description}
    except (TypeError, ValueError):
        return {"valid": False, "description": "Invalid input: values must be numeric"}
