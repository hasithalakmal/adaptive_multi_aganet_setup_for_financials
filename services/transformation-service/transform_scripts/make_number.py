import re

def process(*args):
    value = args[0]
    if value is None or str(value).strip() == "":
        return {"outputs": {"value": None}}
    # Remove thousands separators (commas), strip currency symbols and whitespace
    cleaned = re.sub(r"[^\d.\-+eE]", "", str(value).strip().replace(",", ""))
    try:
        num = float(cleaned)
        # Return int if no fractional part, otherwise float
        result = int(num) if num == int(num) else num
        return {"outputs": {"value": result}}
    except ValueError:
        return {"outputs": {"value": None}}
