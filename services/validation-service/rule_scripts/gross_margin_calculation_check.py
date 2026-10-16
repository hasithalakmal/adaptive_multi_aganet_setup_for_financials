def process(*args):
    grossprofit, sales = args
    try:
        grossprofit=float(grossprofit); sales=float(sales)
        if sales==0:
            return {'valid':False,'description':'sales cannot be zero'}
        expected=(grossprofit/sales)*100
        return {'valid':True,'description':'grossmarginpct equals {0:.2f}'.format(expected)}
    except Exception as e:
        return {'valid':False,'description':'invalid numeric input'}