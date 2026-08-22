import re
from datetime import datetime

_FORMATS = [
    "%Y-%m-%d", "%d/%m/%Y", "%m/%d/%Y",
    "%d-%m-%Y", "%Y/%m/%d", "%d %b %Y",
    "%d %B %Y", "%b %d, %Y", "%B %d, %Y",
    "%Y%m%d",
]

def process(*args):
    value = args[0]
    if value is None or str(value).strip() == "":
        return {"outputs": {"value": None}}
    s = str(value).strip()
    for fmt in _FORMATS:
        try:
            dt = datetime.strptime(s, fmt)
            return {"outputs": {"value": dt.strftime("%Y-%m-%d")}}
        except ValueError:
            continue
    # Return as-is if no format matches (don't corrupt the value)
    return {"outputs": {"value": s}}
