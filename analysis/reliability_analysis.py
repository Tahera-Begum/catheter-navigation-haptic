import numpy as np,pandas as pd
from scipy.stats import f
from pathlib import Path
import sys
root=Path(__file__).resolve().parent.parent
d=pd.read_csv(sys.argv[1] if len(sys.argv)>1 else root/'data/processed/trials_clean.csv')
out=Path(sys.argv[2]) if len(sys.argv)>2 else root/'reproduced_reliability'; out.mkdir(parents=True,exist_ok=True)
cols={'error_score_mm':'mean_error','rmse_mm':'rms_error','completion_time_s':'completion_time','path_efficiency':'path_efficiency'}
counts=d.groupby(['subject','size']).size(); bad=counts[counts!=4]; print('Incomplete blocks:',bad)
assert not d.duplicated(['subject','size','round','condition']).any()
keep=~pd.MultiIndex.from_frame(d[['subject','size']]).isin(bad.index)
a=d.loc[keep].groupby(['subject','round'])[list(cols)].mean().rename(columns=cols).reset_index().rename(columns={'subject':'participant'})
assert len(a)==46 and not a.isna().any().any()
a.to_csv(out/'reliability_data.csv',index=False)
def calc(a):
 rows=[]
 for m in cols.values():
  x=a.pivot(index='participant',columns='round',values=m).to_numpy(); n,k=x.shape
  g=x.mean(); B=k*np.sum((x.mean(1)-g)**2)/(n-1); J=n*np.sum((x.mean(0)-g)**2)/(k-1); E=np.sum((x-x.mean(1)[:,None]-x.mean(0)+g)**2)/((n-1)*(k-1))
  c=(B-E)/(B+(k-1)*E); r=(B-E)/(B+(k-1)*E+k*(J-E)/n); r2=k*r/(1+(k-1)*r)
  df1=n-1; df2=(n-1)*(k-1); F=B/E
  fl=F/f.ppf(.975,df1,df2); fu=F*f.ppf(.975,df2,df1)
  cl=(fl-1)/(fl+k-1); cu=(fu-1)/(fu+k-1)
  # McGraw-Wong / Pingouin approximate absolute agreement F interval
  fj=J/E; v=(k-1)*(n-1)*(k*r*fj+n*(1+(k-1)*r)-k*r)**2/((n-1)*k*k*r*r*fj*fj+(n*(1+(k-1)*r)-k*r)**2)
  q=f.ppf(.975,n-1,v); q2=f.ppf(.975,v,n-1)
  lo=n*(B-q*E)/(q*(k*J+(k*n-k-n)*E)+n*B); hi=n*(q2*B-E)/(k*J+(k*n-k-n)*E+n*q2*B)
  diff=x[:,1]-x[:,0]; sd=diff.std(ddof=1)
  rows.append(dict(metric=m,n=n,ICC_C1=c,C1_low=cl,C1_high=cu,ICC_A1=r,A1_low=lo,A1_high=hi,ICC_A2=r2,A2_low=k*lo/(1+(k-1)*lo),A2_high=k*hi/(1+(k-1)*hi),SEM=sd/np.sqrt(2),MDC95=1.96*sd,bias=diff.mean(),LoA_low=diff.mean()-1.96*sd,LoA_high=diff.mean()+1.96*sd))
 return pd.DataFrame(rows)
r=calc(a); r.to_csv(out/'reliability_results.csv',index=False); calc(a[~a.participant.isin(bad.index.get_level_values(0))]).to_csv(out/'sensitivity_excluding_incomplete_participant.csv',index=False); print(r.to_string(index=False))
