def process(*args):
    import pandas as pd
    val=args[0]
    if val is None or (isinstance(val,float) and pd.isna(val)):
        val=0
    return {"outputs":{"noncurrent_assets_m":val}}
