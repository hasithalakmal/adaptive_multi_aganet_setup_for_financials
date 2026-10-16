from math import isclose
import re
import sys
import json


def process(*args):
    try:
        sum_actual = sum(args[0] + args[1] + args[2])
        if isclose(sum_actual, args[3], abs_tol=0.01):
            return {"valid": True, "description": f"Sum {sum_actual} matches total current liabilities {args[3]}"}
        else:
            return {"valid": False, "description": f"Sum {sum_actual} does not match total current liabilities {args[3]}, difference {abs(sum_actual - args[3])}"}
    except Exception as e:
        return {"valid": False, "description": f"Validation error: {str(e)}"}