import sys
def process(pretax_income_usd_m, tax_expense_usd_m, net_income_usd_m):
    try:
        pretax = float(pretax_income_usd_m)
        tax = float(tax_expense_usd_m)
        net = float(net_income_usd_m)
        expected = pretax - tax
        valid = abs(net - expected) < 1e-6
        if valid:
            desc = f"Net Income (${net:.2f}M) correctly equals Pretax Income (${pretax:.2f}M) minus Tax Expense (${tax:.2f}M)."
        else:
            diff = net - expected
            desc = f"Mismatch: Net Income (${net:.2f}M) differs from Pretax (${pretax:.2f}M) - Tax (${tax:.2f}M) = ${expected:.2f}M by {diff:.2f}M."
        return {"valid": valid, "description": desc}
    except (ValueError, TypeError):
        return {"valid": False, "description": "Invalid input: numeric values required for pretax income, tax expense, and net income."
    except Exception as e:
        return {"valid": False, "description": f"Validation error: {str(e)}"}