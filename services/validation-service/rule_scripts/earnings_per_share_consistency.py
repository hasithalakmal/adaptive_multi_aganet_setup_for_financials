def process(*args):
    profit, headcount = args
    try:
        if headcount == 0:
            return {"valid": False, "description": "headcount is zero"}
        eps = profit / headcount
        return {"valid": True, "description": f"EPS computed as {eps:.4f}"}
    except Exception as e:
        return {"valid": False, "description": str(e)}}