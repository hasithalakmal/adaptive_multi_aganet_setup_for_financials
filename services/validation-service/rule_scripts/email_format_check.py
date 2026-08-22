import re

_EMAIL_RE = re.compile(r"^[a-zA-Z0-9._%+\-]+@[a-zA-Z0-9.\-]+\.[a-zA-Z]{2,}$")

def process(*args):
    value = args[0]
    if value is None or str(value).strip() == "":
        return {"valid": False, "description": "Email is null or empty"}
    if _EMAIL_RE.match(str(value).strip()):
        return {"valid": True, "description": "OK"}
    return {"valid": False, "description": f"Value '{value}' is not a valid email address"}
