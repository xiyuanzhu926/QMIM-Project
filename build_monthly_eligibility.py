"""Build a company-level as-of trading eligibility snapshot from the already cleaned security-level CRSP data.

Usage: python build_monthly_eligibility.py
Both input files should be in the same directory. No source file is modified.
"""
from pathlib import Path
import pandas as pd
ROOT = Path(__file__).resolve().parent
security = pd.read_csv(
    ROOT / '2010_2025_Top100_Cleaned.csv',
    usecols=['dlycaldt','permco','permno','tradingstatusflg','dlydelflg','dlyprc','dlycap'],
    parse_dates=['dlycaldt'],low_memory=False)
returns = pd.read_csv(
    ROOT / '2010_2025_Company_Returns.csv',
    usecols=['dlycaldt'], parse_dates=['dlycaldt'])
trade_days = pd.DatetimeIndex(sorted(returns.dlycaldt.unique()))
formation = (pd.Series(trade_days,index=trade_days)
             .resample('ME').last()
             .loc['2012-12-01':'2025-11-30'].dropna())
valid = security.loc[
    security.dlycaldt.isin(formation.values)
    & security.tradingstatusflg.eq('A')
    & security.dlydelflg.eq('N')
    & security.dlyprc.gt(0)
    & security.dlycap.gt(0)
]
eligibility = (valid.groupby(['dlycaldt','permco'],as_index=False)
               .agg(active_share_classes=('permno','nunique'))
               .rename(columns={'dlycaldt':'formation_date'}))
assert eligibility.formation_date.nunique() == len(formation)
assert not eligibility.duplicated(['formation_date','permco']).any()
eligibility.to_csv(ROOT/'QMIM_Monthly_Company_Eligibility.csv', index=False)
print('Created',len(eligibility),'company-month records for',len(formation),'formation dates')
