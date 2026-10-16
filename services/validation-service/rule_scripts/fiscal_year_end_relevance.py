import importlib.util
import sys
import traceback


def process(*args):
    fiscal_year_end = args[0]
    years = ['1900-12-31', '2000-12-31', '2100-12-31', '2500-12-31', '3000-12-31']
    fiscal_year_end_str = str(fiscal_year_end).split(' ')[0]
    valid = (fiscal_year_end in years) or (fiscal_year_end_str[-4:] == "12-31")
    description = ("Fiscal year end is a valid month-end date (found '12-31').") if valid else ("Fiscal year end must be a month-end format 'YYYY-MM-DD' and not a whole year like '2024'. Check the format.")
    return {"valid": valid, "description": description}


def _import_pandas():
    try:
        if "pandas" in sys.modules:
            return sys.modules["pandas"]
        spec = importlib.util.find_spec("pandas")
        if spec is None:
            print("WARNING: pandas not found. Tests or environment may be importing main via another mechanism.")
            return None

        # Pre-import _dummies for compatibility
        try:
            importlib.util.spec_from_file_location
            _dummy_loc = spec.locator
            _dummy_path = _dummy_loc("_dummies")
            if _dummy_path:
                print("INFO: Found _dummies at", _dummy_path)
        except Exception:
            pass

        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        sys.modules["pandas"] = mod
        return mod
    except Exception as e:
        print("ERROR: Failed to import pandas:", e)
        print(traceback.format_exc())
        return None


# Immediately attempt to import pandas
try:
    _pd = _import_pandas()
    if _pd:
        print("INFO: Successfully imported pandas at", _pd.__file__) if hasattr(_pd, "__file__") else "INFO: Successfully imported pandas")
except Exception as e:
    print("CRITICAL: Failed in _import_pandas:", e)
    print(traceback.format_exc())


def main():
    print("Calling process...")
    result = process('2100-12-31')
    print(result)
    return result


if __name__ == "__main__":
    main()
