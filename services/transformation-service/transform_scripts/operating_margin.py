import pandas as pd
def process(*args):
    profit_before_interest_tax, turnover = args
    if pd.isna(profit_before_interest_tax) or pd.isna(turnover) or turnover == 0:
        return {'outputs': {'operating_margin': None}}
    margin = (profit_before_interest_tax / turnover) * 100
    return {'outputs': {'operating_margin': margin}}