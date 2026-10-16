import pandas as pd

def process(*args):
  df=[]
  for a in args:
    if isinstance(a,pd.DataFrame): df.append(a)
    else:
      p=pd.DataFrame(columns=['t'])
      if isinstance(a,pd.Series): p[pd.notna(a)]=a.dropna().values
      elif isinstance(a,(list,tuple)): p[pd.notna(pd.Series(a))]=pd.Series(a).dropna().values
      else: p[0]=a
      df.append(p)
  r=pd.concat(df,axis=1,keys=['long_term_borrowings','deferred_tax_liabilities','other_non_current_liabilities'])
  r[r['long_term_borrowings']]=r['long_term_borrowings'].fillna(0)
  r[r['deferred_tax_liabilities']]=r['deferred_tax_liabilities'].fillna(0)
  r[r['other_non_current_liabilities']]=r['other_non_current_liabilities'].fillna(0)
  r['ncl_sum']=r['long_term_borrowings']+r['deferred_tax_liabilities']+r['other_non_current_liabilities']
  valid=r['ncl_sum'].abs().le(0.01)
  return {"valid": bool(valid), "description": "Total non-current liabilities is the sum of long-term borrowings, deferred tax liabilities, and other non-current liabilities" if valid else "Mismatch: sum of components does not match total non-current liabilities"}
