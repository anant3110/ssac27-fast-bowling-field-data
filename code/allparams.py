import pandas as pd,numpy as np,ast,warnings;warnings.filterwarnings('ignore')
from scipy import stats
import statsmodels.formula.api as smf
from statsmodels.stats.multitest import multipletests
import os
_HERE=globals().get('RELEASE_DIR') or os.path.dirname(os.path.abspath(__file__))
WS_CODE={'Bengaluru':'BLR001','Delhi':'DEL002','Ludhiana':'LDH001','Raipur':'RAI001'}   # city to the internal workshop label used throughout
WS4=list(WS_CODE.values())
def load_raw():
    """Release ball file in the layout the analysis blocks expect. Bowler and session codes come from the file."""
    L=pd.read_csv(os.path.join(_HERE,'..','data','balls.csv'))
    L['group']=L.workshop.map(lambda w:WS_CODE.get(w,w)); L['session_id']=L.session; L['idx']=L.ball_number
    L['person']=L.bowler_A; L['person_53']=L.bowler_A; L['person_43']=L.bowler_B
    L['ambiguous_name']=L.bowler_C.isna()&L.bowler_A.notna()   # scheme C keeps only bowlers with a scheme C code
    fields=[c for c in L.columns if c not in ('bowler_D','bowler_A','bowler_B','bowler_C','session','workshop','ball_number','export_version','group','session_id','idx','person','person_53','person_43','ambiguous_name','speed_kmph')]
    pdm=dict(zip(zip(L.session_id,L.idx),L.bowler_D))
    return L[['group','session_id','idx']+fields+['speed_kmph','person','person_53','person_43','ambiguous_name']].copy(),pdm
_raw0,PD_MAP=load_raw()
d=_raw0.copy()
d=d[d.speed_kmph.notna()]
d=d[(d['General.MaxRunUpSpeed']>200)&(d['General.MaxRunUpSpeed']<900)].copy()
L=lambda x: [float(a) for a in ast.literal_eval(str(x)) if a is not None]
rl=d['RunUp.StrideLengths'].apply(L); rs=d['RunUp.StrideSpeeds'].apply(L); rg=d['RunUp.GroundContactTimes'].apply(L); rf=d['RunUp.FlightTimes'].apply(L)
ks=d['General.KinematicSequenceSpeeds'].apply(L)
d['RU_nSteps']=rl.apply(len)
d['RU_meanStrideLen']=rl.apply(np.mean); d['RU_lastStrideLen']=rl.apply(lambda v:v[-1])
d['RU_meanStrideSpeed']=rs.apply(np.mean); d['RU_last3StrideSpeed']=rs.apply(lambda v:np.mean(v[-3:]))
d['RU_accel_lastminusfirst']=rs.apply(lambda v:v[-1]-v[0])
d['RU_meanGCT']=rg.apply(np.mean); d['RU_meanFlight']=rf.apply(np.mean)
for i,n in enumerate(['SEQ_peak1','SEQ_peak2','SEQ_peak3','SEQ_peak4']): d[n]=ks.apply(lambda v:v[i] if len(v)>i else np.nan)
d['KneeDominant']=(d['General.Dominance']=='Knee Dominant').astype(float)
d['TrunkFlex_FFCtoBR']=d['Release.ForwardBend']-d['FrontFootContact.ForwardBend']
d['TrunkFlex_BFCtoBR']=d['Release.ForwardBend']-d['BackFootContact.ForwardBend']
d['CounterRot_BFCtoFFC']=d['FrontFootContact.ShoulderAngle']-d['BackFootContact.ShoulderAngle']
d['ws']=d['group']
skip={'group','session_folder','session_id','idx','General.KinematicSequenceSpeeds','General.KinematicSequenceOrder','General.BackFootLanding','General.Dominance','RunUp.StrideLengths','RunUp.StrideSpeeds','RunUp.GroundContactTimes','RunUp.FlightTimes','speed_kmph','has_meta','bowler_id','person','ws','BackFootContact.BackFootLandingDirection'}
P=[c for c in d.columns if c not in skip]
rows=[]
for c in P:
  x=pd.to_numeric(d[c],errors='coerce'); dd=d.assign(v=x)[['v','speed_kmph','person','ws']].dropna()
  if dd.v.nunique()<5: rows.append((c,len(dd),dd.person.nunique(),np.nan,np.nan,np.nan,np.nan,np.nan,np.nan,np.nan,np.nan)); continue
  # reliability: ICC(1) via random intercept
  try:
    m0=smf.mixedlm('v~1',dd,groups=dd.person).fit(reml=True); vb=m0.cov_re.iloc[0,0]; icc=vb/(vb+m0.scale)
  except Exception: icc=np.nan
  b=dd.groupby('person').agg(v=('v','mean'),sp=('speed_kmph','mean'))
  r,p=stats.spearmanr(b.v,b.sp)
  dd['vm']=dd.groupby('person').v.transform('mean'); dd['vd']=dd.v-dd.vm
  sd=b.v.std()
  dd['vmz']=(dd.vm-dd.vm.mean())/sd; dd['vdz']=dd.vd/sd
  try:
    m=smf.mixedlm('speed_kmph~vmz+vdz+C(ws)',dd,groups=dd.person).fit(reml=True)
    bb,pb,bw,pw=m.params['vmz'],m.pvalues['vmz'],m.params['vdz'],m.pvalues['vdz']
  except Exception: bb=pb=bw=pw=np.nan
  rows.append((c,len(dd),dd.person.nunique(),round(dd.v.median(),1),round(icc,2),round(r,2),p,round(bb,2),pb,round(bw,2),pw if pw==pw else np.nan))
R=pd.DataFrame(rows,columns=['param','n_del','n_bowl','median','ICC','rho_bowler','p_rho','between_kmh_perSD','p_between','within_kmh_perSD','p_within'])
ok=R.p_rho.notna()
R.loc[ok,'q_rho']=multipletests(R.loc[ok,'p_rho'],method='fdr_bh')[1]
okb=R.p_between.notna(); R.loc[okb,'q_between']=multipletests(R.loc[okb,'p_between'],method='fdr_bh')[1]
okw=R.p_within.notna(); R.loc[okw,'q_within']=multipletests(R.loc[okw,'p_within'],method='fdr_bh')[1]
R=R.sort_values('p_rho')
pd.set_option('display.width',260,'display.max_rows',100)
for c in ['p_rho','p_between','p_within','q_rho','q_between','q_within']: R[c]=R[c].round(3)
print(R.to_string(index=False))
os.makedirs(os.path.join(_HERE,'..','outputs'),exist_ok=True); R.to_csv(os.path.join(_HERE,'..','outputs','all_params_screen.csv'),index=False)
print('bowlers',d.person.nunique(),'deliveries',len(d))
