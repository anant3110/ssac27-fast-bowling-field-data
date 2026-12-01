import os,json,warnings,collections,sys,re,glob,hashlib
warnings.filterwarnings('ignore')
RELEASE_DIR=os.path.dirname(os.path.abspath(__file__))
AD=os.path.join(RELEASE_DIR,'..','data')
OUT=os.path.normpath(os.path.join(RELEASE_DIR,'..','outputs')); os.makedirs(OUT,exist_ok=True)
src=open(os.path.join(RELEASE_DIR,'allparams.py')).read().split("rows=[]")[0]
exec(src)
import numpy as np, pandas as pd
P=[c for c in P if c not in ('person_53','person_43','ambiguous_name')]
# implausible-value rule (applied before everything, all schemes)
d0=d.copy()
ok_ru=(d['General.MaxRunUpSpeed']>=300)&(d['General.MaxRunUpSpeed']<=900)
ok_js=(d['Jump.StrideSpeed']>=300)&(d['Jump.StrideSpeed']<=900)
RULE={}
for lab,bad in [('run-up speed outside 300-900',~ok_ru),('stride (jump) speed outside 300-900',~ok_js),('either rule',~(ok_ru&ok_js))]:
    rem=d[bad]; gone=set(rem.person_53.dropna())-set(d[~bad].person_53.dropna())
    RULE[lab]=(len(rem),len(gone)); print('RULE',lab,'balls removed',len(rem),'person_53 bowlers removed entirely',len(gone))
d=d[ok_ru&ok_js].copy()
print('balls after rule',len(d),'person_53',d.person_53.nunique(),'person_43',d.person_43.nunique())
d['ws']=d['group']
d['person_D']=None
d['sp']=d.speed_kmph; d['jump']=d['Jump.StrideSpeed']/100; d['runup']=d['General.MaxRunUpSpeed']/100
d['knee']=d['FrontFootContact.FrontFootKneeAngle']; d['trunk']=d['TrunkFlex_FFCtoBR']; d['arm']=d['General.MaxArmRotationSpeed']; d['armpos']=d['FrontFootContact.BowlingArmPosition']
for c in P: d[c]=pd.to_numeric(d[c],errors='coerce')
# scheme D: merge same name only if same capture day 
d['person_D']=[PD_MAP[k_] for k_ in zip(d.session_id,d.idx)]   # stored bowler codes
# TIER 1 rules (detection errors), all schemes, after the 3-9 m/s approach rule
def _mx(v):
    try: return max([x for x in json.loads(v) if x is not None] or [0])
    except Exception: return 0
d['fl_max']=d['RunUp.FlightTimes'].apply(_mx)
d['t1_fl']=d.fl_max>1000; d['t1_sp']=~d.speed_kmph.between(60,160); d['t1']=d.t1_fl|d.t1_sp
d_all=d.copy(); T1TXT={}
print('balls before tier 1',len(d_all))
for lab,m_ in [('run-up flight time > 1000 ms',d.t1_fl),('speed outside 60-160 km/h',d.t1_sp),('either tier 1 rule',d.t1)]:
    rem=d[m_]; rest=d[~m_]
    for sc_,col_ in [('D','person_D'),('A','person_53')]:
        gone=set(rem[col_].dropna())-set(rest[col_].dropna())
        T1TXT[(lab,sc_)]=(len(rem),rem[col_].nunique(),len(gone))
        print('TIER1',lab,sc_,'balls',len(rem),'bowlers affected',rem[col_].nunique(),'bowlers lost',len(gone))
d=d[~d.t1].copy()
print('balls after tier 1',len(d),'D bowlers',d.person_D.nunique(),'A bowlers',d.person_53.nunique())
d['gct_cv']=rg.apply(lambda v:np.std(v[-6:])/np.mean(v[-6:]) if len(v)>=6 else np.nan)
d['len_cv']=rl.apply(lambda v:np.std(np.diff(v[-6:])) if len(v)>=6 else np.nan)
d['spd_mono']=rs.apply(lambda v:np.mean(np.diff(v)>0))
ALIAS=['sp','jump','runup','knee','trunk','arm','armpos','gct_cv','len_cv','spd_mono']
NUM=list(dict.fromkeys(P+ALIAS))
SCH={'D':(d,'person_D'),'A':(d,'person_53'),'B':(d,'person_43'),'C':(d[~d.ambiguous_name],'person_53')}
LAB={'D':'D: 44 same-day merge (primary)','A':'A: 53 capture IDs','B':'B: 43 all same-name merged','C':'C: 35 doubtful names dropped'}

R=collections.OrderedDict(); TABLES={}
def put(block,metric,s,val): R.setdefault(block,collections.OrderedDict()).setdefault(metric,{})[s]=val
def cen(x,ws): return x-x.groupby(ws).transform('mean')
def crho(x,y,ws):
    t=pd.DataFrame({'x':x,'y':y,'w':ws}).dropna()
    if len(t)<5: return np.nan,np.nan,len(t)
    r,p=stats.spearmanr(cen(t.x,t.w),cen(t.y,t.w)); return r,p,len(t)
def btab(dd,col):
    b=dd.groupby(col)[NUM].mean(); b['ws']=dd.groupby(col).ws.first(); b['n']=dd.groupby(col).size(); return b
def noci(m,k): ci=m.conf_int().loc[k]; return ci[0],ci[1]
def t2flags(dd,col,thr=3.5):
    g=dd.groupby(col)
    def rz(c):
        med=g[c].transform('median'); mad=g[c].transform(lambda z:(z-z.median()).abs().median())*1.4826
        return (dd[c]-med)/mad.replace(0,np.nan)
    a=(rz('sp').abs()>thr).fillna(False); b_=(rz('jump').abs()>thr).fillna(False)
    c_=(dd.RU_nSteps<0.6*g.RU_nSteps.transform('median')).fillna(False)
    e_=(dd.idx==dd.groupby('session_id').idx.transform('min'))&(dd.sp==dd.groupby('session_id').sp.transform('min'))&(dd.groupby('session_id').idx.transform('size')>=4)
    return a|b_|c_|e_
# ================= BLOCK 0: main model (ball level, no averaging) =================
import warnings as _w
MAIN={}; MAINROWS=[]
F1='speed_kmph ~ jump_b + jump_w + knee_b + knee_w + trunk_b + trunk_w + o + o2 + C(ws)'
F0='speed_kmph ~ o + o2 + C(ws)'
F2=F1+' + armpos_b + armpos_w'
C1=['speed_kmph','ws','jump','knee','trunk']; C2=C1+['armpos']
def _prep(x,gid):
    x=x.copy(); x['bid']=x[gid]
    if 'o' not in x.columns:
        x['o']=x.groupby('session_id').idx.rank(method='first')-1
    x['o2']=x.o**2
    for k in ['jump','knee','trunk','armpos']:
        x[k+'_b']=x.groupby('bid')[k].transform('mean'); x[k+'_w']=x[k]-x[k+'_b']
    return x
# ---- deterministic mixed-model fitting (stabilise patch, 26 Nov 2026) ----
# Every mixed model is fitted with the same fixed, ordered list of optimizers. The fit with the highest REML
# log-likelihood among those returning finite estimates is kept (ties go to the earlier optimizer in the list).
OPT_LIST=[('lbfgs',dict(maxiter=5000)),('bfgs',dict(maxiter=5000)),('powell',dict(maxiter=20000,xtol=1e-8,ftol=1e-10)),('nm',dict(maxiter=500,maxfun=1000,xtol=1e-6,ftol=1e-8)),('cg',dict(maxiter=5000))]
AGREE_TOL=0.01
import multiprocessing as _mp, pickle as _pk
_MAKE=[None]
def _one_opt(i):
    name,kw=OPT_LIST[i]
    try:
        with _w.catch_warnings(record=True) as w_:
            _w.simplefilter('always')
            mm=_MAKE[0]().fit(reml=True,method=name,**kw)
        if np.all(np.isfinite(mm.fe_params.values)) and np.isfinite(mm.llf) and np.all(np.isfinite(mm.bse_fe.values)) and np.all(np.isfinite(mm.cov_re.values)):
            return (name,_pk.dumps(mm),[str(x.message) for x in w_])
    except Exception:
        pass
    return None
def _best_fit(make):
    # the five optimizers run in parallel worker processes; results do not depend on that
    _MAKE[0]=make
    with _mp.get_context('fork').Pool(len(OPT_LIST)) as pool: res=pool.map(_one_opt,range(len(OPT_LIST)))
    fits=[(r[0],_pk.loads(r[1]),r[2]) for r in res if r is not None]
    if not fits: raise RuntimeError('no optimizer returned finite estimates')
    best=fits[0]
    for f_ in fits[1:]:
        if f_[1].llf>best[1].llf: best=f_
    nag=sum(1 for f_ in fits if float(np.max(np.abs(f_[1].fe_params.values-best[1].fe_params.values)))<=AGREE_TOL)
    return best[1],best[2],best[0],nag,len(fits)
class _MM:
    """Drop-in for smf.mixedlm(...).fit(reml=True) that uses the fixed optimizer list."""
    def __init__(self,f,data,groups=None,re_formula=None): self.f,self.data,self.groups,self.re=f,data,groups,re_formula
    def fit(self,reml=True,**kw):
        return _best_fit(lambda: smf.mixedlm(self.f,self.data,groups=self.groups,re_formula=self.re))[0]
def _fit(f,x,cols,slope=False):
    # primary model: random intercept per bowler. slope=True adds a random slope for ball order (sensitivity only).
    x=x.dropna(subset=cols+['o','o2'])
    try:
        if slope: m,wl,opt,nag,nok=_best_fit(lambda: smf.mixedlm(f,x,groups=x.bid,re_formula='~o')); struct='random intercept and slope'
        else: m,wl,opt,nag,nok=_best_fit(lambda: smf.mixedlm(f,x,groups=x.bid)); struct='random intercept per bowler'
    except Exception:
        if not slope: raise
        m,wl,opt,nag,nok=_best_fit(lambda: smf.mixedlm(f,x,groups=x.bid)); struct='random intercept only (slope model returned no finite fit)'
    note=f'{struct}; kept {opt} (highest REML log-likelihood of the five optimizers tried; {nag} of {nok} finite fits agree within {AGREE_TOL} on all fixed effects; converged flag {bool(m.converged)})'
    ci=m.conf_int(); fe=[k for k in m.fe_params.index if not k.startswith('C(') and k!='Intercept']
    co=pd.DataFrame({'coef':m.fe_params[fe],'lo':ci.loc[fe,0],'hi':ci.loc[fe,1],'p':m.pvalues[fe]})
    sds=m.cov_re.iloc[1,1]**.5 if m.cov_re.shape[0]>1 else np.nan
    return dict(co=co,note=note,sdi=m.cov_re.iloc[0,0]**.5,sds=sds,sdr=m.scale**.5,n=len(x),nb=x.bid.nunique(),nw=len(wl),wmsg=(wl[0][:70] if wl else ''),opt=opt,nagree=nag,nok=nok,conv=bool(m.converged),llf=float(m.llf))
def _run(x,gid,tag,sc,models=('M1',),slope=False):
    xp=_prep(x,gid)
    for mn,f,cols in [('M1',F1,C1),('M0',F0,C1),('M2',F2,C2)]:
        if mn not in models: continue
        r=_fit(f,xp,cols,slope); MAIN[(sc,tag,mn)]=r
        for k,v in r['co'].iterrows(): MAINROWS.append((sc,tag,mn,k,v.coef,v.lo,v.hi,v.p,r['opt'],r['nagree'],r['conv']))
        print('BLOCK0',sc,tag,mn,'n',r['n'],'bowlers',r['nb'],r['note'],'warnings',r['nw'],r['wmsg'])
for sc_,(dd_,col_) in SCH.items(): _run(dd_,col_,'main',sc_,('M1','M0','M2'))
_dall=d_all.copy(); _dall['t2']=t2flags(_dall,'person_D').values
_dm=_dall[~_dall.t1]
_run(_dall.drop(columns=[c for c in ['o'] if c in _dall.columns]),'person_D','no tier 1 rule','D')
_run(_dall[~(_dall.t1|_dall.t2)],'person_D','tier 1 and tier 2 dropped','D')
_dmp=_prep(_dm,'person_D'); _fast=_dmp.sort_values('speed_kmph',ascending=False,kind='mergesort').groupby('person_D').head(3)
_run(_fast,'person_D','fastest 3 per bowler (Worthington-matched selection)','D')
SLOPE_TAG='random slope for ball order (sensitivity)'
for sc_,(dd_,col_) in SCH.items(): _run(dd_,col_,SLOPE_TAG,sc_,('M1',),slope=True)
pd.DataFrame(MAINROWS,columns=['scheme','variant','model','term','coef','ci_lo','ci_hi','p','optimizer_kept','n_optimizers_agree','converged_flag_kept']).to_csv(OUT+'/0_Main_model_coefficients.csv',index=False)
# ================= BLOCK 18: model fit diagnostics (optimizer comparison) =================
def block18():
    _da=d_all.copy(); _da['t2']=t2flags(_da,'person_D').values
    cases=[('Scheme D, main, M1 (primary)',F1,C1,_prep(SCH['D'][0],'person_D')),
           ('Scheme D, no tier 1 rule, M1',F1,C1,_prep(_da.drop(columns=[c for c in ['o'] if c in _da.columns]),'person_D')),
           ('Scheme C, main, M2',F2,C2,_prep(SCH['C'][0],'person_53'))]
    ALL=[('lbfgs',dict(maxiter=5000)),('bfgs',dict(maxiter=5000)),('cg',dict(maxiter=5000)),('powell',dict(maxiter=20000,xtol=1e-8,ftol=1e-10)),('nm',dict(maxiter=50000,maxfun=100000,xtol=1e-8,ftol=1e-10))]
    rows=[]
    for name,f,cols,xp in cases:
        x=xp.dropna(subset=cols+['o','o2'])
        for struct,kw in [('random intercept and slope',dict(re_formula='~o')),('random intercept only',{})]:
            for opt,ok_ in ALL:
                r=dict(case=name,structure=struct,optimizer=opt)
                try:
                    with _w.catch_warnings():
                        _w.simplefilter('ignore')
                        m=smf.mixedlm(f,x,groups=x.bid,**kw).fit(reml=True,method=opt,**ok_)
                    fe=m.fe_params
                    r.update(converged=bool(m.converged),reml_loglik=float(m.llf),jump_b=float(fe['jump_b']),knee_b=float(fe['knee_b']),trunk_b=float(fe['trunk_b']),random_slope_sd=(float(m.cov_re.iloc[1,1]**.5) if m.cov_re.shape[0]>1 else np.nan))
                except Exception as e:
                    r.update(converged=False,reml_loglik=np.nan,jump_b=np.nan,knee_b=np.nan,trunk_b=np.nan,random_slope_sd=np.nan)
                rows.append(r)
    D=pd.DataFrame(rows); D.to_csv(OUT+'/18_Model_fit_diagnostics.csv',index=False)
    M=['## 18 Model fit diagnostics','','The same mixed model refitted with five optimizers (REML). The script keeps, for every mixed model, the optimizer with the highest log-likelihood among those returning finite estimates (see the main model section). Rows are written in full to 18_Model_fit_diagnostics.csv.','','| Model | Random part | Optimizer | Converged flag | REML log-likelihood | jump_b | knee_b | trunk_b | Random-slope SD |','|---|---|---|---|---|---|---|---|---|']
    for r in D.itertuples(): M.append(f'| {r.case} | {r.structure} | {r.optimizer} | {r.converged} | {r.reml_loglik:.3f} | {r.jump_b:.3f} | {r.knee_b:.3f} | {r.trunk_b:.3f} | {("%.3f"%r.random_slope_sd) if r.random_slope_sd==r.random_slope_sd else ""} |')
    M.append('')
    return M
B18_MD=block18()
def _pf(p): return '<0.0001' if p<1e-4 else f'{p:.3g}'
MAIN_MD=['## Main model','','Ball-level mixed model, no averaging. Every ball that survives the stated rules is used. Speed (km/h) is modelled with each bowler\'s own typical value (_b, the bowler mean) and the ball\'s deviation from that typical value (_w) for approach speed (jump, m/s), front knee angle at foot contact (knee, degrees) and trunk flexion from front foot contact to ball release (trunk, degrees), plus ball order in the capture (o, first ball = 0, and o squared) and workshop. Bowlers have a random intercept (one per bowler); ball order and its square are fixed effects shared by all bowlers (REML; five optimizers are tried in a fixed order and the fit with the highest log-likelihood is kept, see block 18). M0 has ball order and workshop only. M1 is the primary model. A version of M1 with an added random slope for ball order per bowler is reported below as a sensitivity check. M2 adds front-foot-contact bowling arm position (armpos_b, armpos_w).','']
_DD=MAIN[('D','main','M1')]
def _dirword(c,pos,neg): return pos if c>0 else neg
def _g(sc,tag,mn,k): return MAIN[(sc,tag,mn)]['co'].loc[k]
J=_g('D','main','M1','jump_b'); JW=_g('D','main','M1','jump_w'); K=_g('D','main','M1','knee_b'); T=_g('D','main','M1','trunk_b'); O=_g('D','main','M1','o'); O2=_g('D','main','M1','o2')
READ=[f'**Plain-English reading (scheme D, {_DD["nb"]} bowlers, {_DD["n"]} balls).** Between bowlers, those whose typical approach speed is 1 m/s higher bowl about {J.coef:.1f} km/h faster (95% CI {J.lo:.1f} to {J.hi:.1f}, p {_pf(J.p)}). On a given ball, a faster than usual approach for that bowler goes with a speed change of {JW.coef:+.1f} km/h per m/s (p {_pf(JW.p)}), so the within-bowler link is {"clear" if JW.p<0.05 else "not clear"}. Bowlers with a larger front knee angle at foot contact are {_dirword(K.coef,"faster","slower")} by {abs(K.coef):.2f} km/h per degree (p {_pf(K.p)}), and bowlers with more trunk flexion are {_dirword(T.coef,"faster","slower")} by {abs(T.coef):.2f} km/h per degree (p {_pf(T.p)}). Ball order in the capture has a {"clear" if min(O.p,O2.p)<0.05 else "weak"} effect on speed (linear term {O.coef:+.2f} km/h per ball, p {_pf(O.p)}; squared term {O2.coef:+.3f}, p {_pf(O2.p)}). Bowlers differ in average speed with an SD of {_DD["sdi"]:.1f} km/h, and ball-to-ball scatter after all this is {_DD["sdr"]:.1f} km/h. Model status: {_DD["note"]}.','']
MAIN_MD+=READ
for sc_ in ['D','A','B','C']:
    r=MAIN[(sc_,'main','M1')]
    MAIN_MD+=[f'### M1, scheme {LAB[sc_]}',f'{r["nb"]} bowlers, {r["n"]} balls. Random part: {r["note"]}. Bowler intercept SD {r["sdi"]:.1f}, residual SD {r["sdr"]:.1f} km/h.'+(f' Fit warnings: {r["nw"]} ({r["wmsg"]}).' if r['nw'] else ''),'','| Term | Coefficient | 95% CI | p |','|---|---|---|---|']
    for k,v in r['co'].iterrows(): MAIN_MD.append(f'| {k} | {v.coef:.3f} | {v.lo:.3f} to {v.hi:.3f} | {_pf(v.p)} |')
    MAIN_MD.append('')
MAIN_MD+=['### M0 (ball order and workshop only) and M2 (M1 plus arm position)','','| Scheme | Model | Term | Coefficient | 95% CI | p | Random part | Intercept SD / residual SD |','|---|---|---|---|---|---|---|---|']
for sc_ in ['D','A','B','C']:
    for mn,terms in [('M0',['o','o2']),('M2',['armpos_b','armpos_w','jump_b','knee_b','trunk_b'])]:
        r=MAIN[(sc_,'main',mn)]
        for k in terms:
            v=r['co'].loc[k]; MAIN_MD.append(f'| {sc_} | {mn} | {k} | {v.coef:.3f} | {v.lo:.3f} to {v.hi:.3f} | {_pf(v.p)} | {r["note"]} | {r["sdi"]:.1f} / {r["sdr"]:.1f} |')
MAIN_MD+=['','### M1 for scheme D under the block 13 ball-handling variants','Ball order is the rank within capture among the balls kept, except for the fastest-three variant, where it is the order in the main data. The bowler mean (_b) is recomputed on the balls kept in each variant. Bowler medians are not applicable to a ball-level model.','','| Variant | Bowlers / balls | Term | Coefficient | 95% CI | p | Random part |','|---|---|---|---|---|---|---|']
for tag in ['main','no tier 1 rule','tier 1 and tier 2 dropped','fastest 3 per bowler (Worthington-matched selection)']:
    r=MAIN[('D',tag,'M1')]
    for k in ['jump_b','jump_w','knee_b','trunk_b']:
        v=r['co'].loc[k]; MAIN_MD.append(f'| {tag} | {r["nb"]} / {r["n"]} | {k} | {v.coef:.3f} | {v.lo:.3f} to {v.hi:.3f} | {_pf(v.p)} | {r["note"]} |')
MAIN_MD+=['','### M1 with a random slope for ball order per bowler (sensitivity), all schemes','Same model and data as the primary M1, with an added random slope for ball order per bowler (fitted with the same best-of-five optimizer rule). Shown beside the primary M1 value for the same term.','','| Scheme | Term | Random intercept and slope | 95% CI | p | Primary M1 (random intercept) | Difference | Intercept SD / slope SD / residual SD |','|---|---|---|---|---|---|---|---|']
for sc_ in ['D','A','B','C']:
    r=MAIN[(sc_,SLOPE_TAG,'M1')]
    for k in ['jump_b','jump_w','knee_b','knee_w','trunk_b','trunk_w','o','o2']:
        v=r['co'].loc[k]; v0=MAIN[(sc_,'main','M1')]['co'].loc[k]; MAIN_MD.append(f'| {sc_} | {k} | {v.coef:.3f} | {v.lo:.3f} to {v.hi:.3f} | {_pf(v.p)} | {v0.coef:.3f} | {v.coef-v0.coef:+.3f} | {r["sdi"]:.1f} / {("%.2f"%r["sds"]) if r["sds"]==r["sds"] else "n/a"} / {r["sdr"]:.1f} |')
MAIN_MD.append('')

for s,(dd,col) in SCH.items():
    dd=dd.copy(); dd['bowler']=dd[col]; b=btab(dd,col)
    B1='1 Sample'
    put(B1,'bowlers (all)',s,len(b)); put(B1,'balls (all)',s,len(dd))
    for w in sorted(dd.ws.unique()):
        put(B1,f'{w} bowlers / balls',s,f'{(b.ws==w).sum()} / {(dd.ws==w).sum()}')
    put(B1,'balls per bowler median (range)',s,f'{b.n.median():.0f} ({b.n.min()}-{b.n.max()})')
    put(B1,'speed mean, bowler level (km/h)',s,b.sp.mean()); put(B1,'speed SD, bowler level (km/h)',s,b.sp.std())
    B2='2 Planned tests'
    for k in ['runup','jump','knee','trunk','armpos','arm']:
        r,p,n=crho(b[k],b.sp,b.ws); put(B2,f'rho {k}',s,r); put(B2,f'p {k}',s,p)
    put(B2,'n bowlers (jump rho)',s,crho(b.jump,b.sp,b.ws)[2])
    m=smf.ols('sp~jump+knee+trunk+armpos+C(ws)',b).fit()
    for k in ['jump','knee','trunk','armpos']: put(B2,f'OLS coef {k}',s,m.params[k]); put(B2,f'OLS p {k}',s,m.pvalues[k])
    put(B2,'OLS adj R2',s,m.rsquared_adj); put(B2,'OLS n',s,int(m.nobs))
    m3=smf.ols('sp~jump+knee+trunk+C(ws)',b).fit()
    for k in ['jump','knee','trunk']: put(B2,f'OLS (no armpos) p {k}',s,m3.pvalues[k])
    put(B2,'OLS (no armpos) n',s,int(m3.nobs))
    m=smf.ols('sp~runup+C(ws)',b).fit(); lo,hi=noci(m,'runup'); put(B2,'run-up slope (km/h per m/s)',s,m.params['runup']); put(B2,'run-up slope 95% CI',s,f'{lo:.1f} to {hi:.1f}')
    band=b[(b.sp>=90)&(b.sp<=115)]; put(B2,'band 90-115: n',s,len(band)); put(B2,'band 90-115: speed SD, bowler level (km/h)',s,band.sp.std())
    for k in ['runup','jump','knee','trunk','armpos','arm']:
        r,p,n=crho(band[k],band.sp,band.ws); put(B2,f'band rho {k}',s,r); put(B2,f'band p {k}',s,p)
    g=b[b.ws.isin(['BLR001','LDH001'])]; put(B2,'BLR+LDH: n',s,len(g))
    for k in ['runup','jump','knee','trunk','armpos','arm']:
        r,p,n=crho(g[k],g.sp,g.ws); put(B2,f'BLR+LDH rho {k}',s,r); put(B2,f'BLR+LDH p {k}',s,p)
    for w in sorted(b.ws.unique()):
        x=b[b.ws!=w]; r,p,n=crho(x.jump,x.sp,x.ws); put(B2,f'leave out {w}: jump rho (n)',s,f'{r:.2f} ({n})')
    B3='3 Variance'
    try:
        mx=_MM('sp~C(ws)',dd,groups=dd.bowler).fit(reml=True); vb=mx.cov_re.iloc[0,0]
        put(B3,'between-bowler share',s,vb/(vb+mx.scale)); put(B3,'within-bowler SD (km/h)',s,mx.scale**.5)
    except Exception as e: put(B3,'between-bowler share',s,'fail')
    t=dd[['sp','runup','knee','trunk','ws','bowler']].dropna().copy()
    for k in ['runup','knee','trunk']:
        t[k+'_m']=t.groupby('bowler')[k].transform('mean'); t[k+'_d']=t[k]-t[k+'_m']
    try:
        mm=_MM('sp~C(ws)+runup_m+runup_d+knee_m+knee_d+trunk_m+trunk_d',t,groups=t.bowler).fit(reml=True)
        for k in ['runup','knee','trunk']:
            put(B3,f'{k} between-bowler effect (km/h per unit)',s,mm.params[k+'_m']); put(B3,f'{k} between p',s,mm.pvalues[k+'_m'])
            put(B3,f'{k} within-bowler effect (km/h per unit)',s,mm.params[k+'_d']); put(B3,f'{k} within p',s,mm.pvalues[k+'_d'])
    except Exception as e: put(B3,'within model',s,'fail '+str(e)[:40])
    B4='4 Reliability'
    for lab,c in [('speed','sp'),('runup','runup'),('jump','jump'),('knee','knee'),('trunk','trunk'),('arm','arm'),('FFC hip-shoulder sep','FrontFootContact.HipShoulderSeparation'),('BFC hip-shoulder sep','BackFootContact.HipShoulderSeparation'),('lateral release angle','Release.LateralReleaseAngle'),('lateral bend','Release.LateralBend')]:
        t=dd[[c,'ws','bowler']].dropna().rename(columns={c:'v'})
        try:
            mx=_MM('v~C(ws)',t,groups=t.bowler).fit(reml=True); vb=mx.cov_re.iloc[0,0]; icc=vb/(vb+mx.scale)
            put(B4,f'ICC(1) {lab}',s,icc); put(B4,f'balls for 0.8 {lab}',s,(0.8*(1-icc)/(0.2*icc)) if icc>0.001 else np.inf)
        except Exception as e: put(B4,f'ICC(1) {lab}',s,'fail')
    B5='5 Full screen'; rows=[]
    for c in P:
        y=b[[c,'sp','ws']].dropna()
        if len(y)<15 or y[c].nunique()<5: continue
        r,p=stats.spearmanr(cen(y[c],y.ws),cen(y.sp,y.ws)); rows.append((c,len(y),r,p))
    F=pd.DataFrame(rows,columns=['measure','n','rho','p']); F['q']=multipletests(F.p,method='fdr_bh')[1]; F.insert(0,'scheme',s); TABLES.setdefault('full_screen',[]).append(F)
    put(B5,'measures tested',s,len(F)); put(B5,'pass q<0.05',s,int((F.q<.05).sum())); put(B5,'pass q<0.10',s,int((F.q<.10).sum()))
    put(B5,'measures passing q<0.05',s,'; '.join(F[F.q<.05].sort_values('p').measure))
    B6='6 Residual screen'
    EX={'Jump.StrideSpeed','General.MaxRunUpSpeed','BackFootContact.StrideSpeed','FrontFootContact.StrideSpeed','RU_last3StrideSpeed','RU_meanStrideSpeed','RU_accel_lastminusfirst','SEQ_peak4','KneeDominant'}
    for lab,x in [('all',b),('BLR+LDH',b[b.ws.isin(['BLR001','LDH001'])])]:
        x=x.copy(); mo=smf.ols('sp~jump+C(ws)' if x.ws.nunique()>1 else 'sp~jump',x).fit(); x['res']=mo.resid
        rows=[]
        for c in P:
            if c in EX: continue
            y=x[[c,'res','ws']].dropna()
            if len(y)<15 or y[c].nunique()<5: continue
            r,p=stats.spearmanr(cen(y[c],y.ws),y.res); rows.append((c,len(y),r,p))
        T=pd.DataFrame(rows,columns=['measure','n','rho_resid','p']); T['q']=multipletests(T.p,method='fdr_bh')[1]; T=T.sort_values('p'); T.insert(0,'sample',lab); T.insert(0,'scheme',s)
        TABLES.setdefault('residual_screen',[]).append(T)
        put(B6,f'{lab}: n bowlers',s,len(x)); put(B6,f'{lab}: measures with p<0.05 / q<0.10',s,f'{(T.p<.05).sum()} of {len(T)} / {(T.q<.10).sum()}')
        for i,(_,r) in enumerate(T.head(8).iterrows()): put(B6,f'{lab}: top {i+1}',s,f'{r.measure} rho {r.rho_resid:+.2f} p {r.p:.3f} q {r.q:.2f} n {r.n}')
        ra=T[T.measure=='General.MaxArmRotationSpeed']
        if len(ra): put(B6,f'{lab}: arm rotation speed rho (n)',s,f'{ra.rho_resid.iloc[0]:+.2f} ({ra.n.iloc[0]})')
    B7='7 Held-out prediction'
    for lab,x0 in [('all',b),('BLR+LDH',b[b.ws.isin(['BLR001','LDH001'])])]:
        x=x0.dropna(subset=['sp','jump','knee','trunk','arm']).copy(); put(B7,f'{lab}: n bowlers',s,len(x))
        for fl,f in [('jump+ws','sp~jump+C(ws)'),('+knee+trunk','sp~jump+knee+trunk+C(ws)'),('+arm','sp~jump+knee+trunk+arm+C(ws)')]:
            if x.ws.nunique()<2: f=f.replace('+C(ws)','')
            pr=[]
            for i in range(len(x)):
                try: pr.append(smf.ols(f,x.drop(x.index[i])).fit().predict(x.iloc[[i]]).iloc[0])
                except Exception: pr.append(np.nan)
            pr=np.array(pr); ok=~np.isnan(pr); y=x.sp.values
            r2=1-((y[ok]-pr[ok])**2).sum()/((y[ok]-y[ok].mean())**2).sum()
            if fl=='jump+ws': r2j=r2
            if fl=='+knee+trunk': put(B7,f'{lab}: jump+knee+trunk+ws LOO R2 minus jump+ws',s,r2-r2j)
            put(B7,f'{lab}: {fl} LOO R2',s,r2); put(B7,f'{lab}: {fl} MAE (km/h)',s,abs(y[ok]-pr[ok]).mean())
    B8='8 Rhythm'
    g4=dd.groupby(col).agg(ws=('ws','first'),n=('sp','size'),sp=('sp','mean'),jump=('jump','mean'),jump_sd=('jump','std'),steps_sd=('RU_nSteps','std'),sp_sd=('sp','std'),gct_cv=('gct_cv','mean'),len_cv=('len_cv','mean'),mono=('spd_mono','mean'))
    g4=g4[g4.n>=4]; put(B8,'bowlers with 4+ balls',s,len(g4))
    for k,lab in [('jump_sd','SD of approach speed'),('steps_sd','SD of step count'),('gct_cv','uneven last 6 contacts'),('len_cv','uneven stride-length build'),('mono','share of strides speeding up')]:
        x=g4.dropna(subset=[k]); r,p,n=crho(x[k],x.sp,x.ws); mo=smf.ols(f'sp~jump+{k}+C(ws)',x).fit()
        put(B8,f'{lab}: rho with speed (n)',s,f'{r:+.2f} ({n})'); put(B8,f'{lab}: p',s,p); put(B8,f'{lab}: p beyond run-up',s,mo.pvalues[k])
    B9='9 Trunk beyond elite max'
    x=b.dropna(subset=['trunk','sp']).copy(); x['hi']=(x.trunk>50.6).astype(int)
    put(B9,'share of bowlers with trunk > 50.6',s,x.hi.mean()); put(B9,'n above / total',s,f'{x.hi.sum()} / {len(x)}')
    x['spc']=cen(x.sp,x.ws); put(B9,'mean speed difference within workshop (km/h)',s,x[x.hi==1].spc.mean()-x[x.hi==0].spc.mean())
    mo=smf.ols('sp~hi+C(ws)',x).fit(); put(B9,'adjusted difference (km/h)',s,mo.params['hi']); put(B9,'p',s,mo.pvalues['hi'])
    B10='10 Jump vs peak run-up'
    x=b[['jump','runup','sp','ws']].dropna().reset_index(drop=True); wc=pd.factorize(x.ws)[0]; rng=np.random.default_rng(1)
    def cn(v,w):
        m=np.bincount(w,weights=v)/np.bincount(w); return v-m[w]
    def diff(ix):
        w=wc[ix]; y=cn(x.sp.values[ix],w); return stats.spearmanr(cn(x.jump.values[ix],w),y)[0]-stats.spearmanr(cn(x.runup.values[ix],w),y)[0]
    obs=diff(np.arange(len(x))); bs=np.array([diff(rng.integers(0,len(x),len(x))) for _ in range(2000)])
    put(B10,'rho jump',s,stats.spearmanr(cn(x.jump.values,wc),cn(x.sp.values,wc))[0]); put(B10,'rho peak run-up',s,stats.spearmanr(cn(x.runup.values,wc),cn(x.sp.values,wc))[0])
    put(B10,'difference (jump minus run-up)',s,obs); put(B10,'bootstrap 95% CI',s,f'{np.nanpercentile(bs,2.5):.2f} to {np.nanpercentile(bs,97.5):.2f}'); put(B10,'share of resamples with difference > 0',s,np.nanmean(bs>0))
    B12='12 Clipped values'
    CL=[]
    for c in P:
        v=dd[c].dropna() if c in dd else pd.Series(dtype=float)
        if len(v)<20: continue
        for e,nm in [(v.max(),'max'),(v.min(),'min')]:
            k=int((v==e).sum())
            if k>=10 and v.nunique()>3: CL.append((s,c,nm,e,k,len(v),k/len(v)))
    CLd=pd.DataFrame(CL,columns=['scheme','measure','end','value','n_at_limit','n','share']); TABLES.setdefault('clipped',[]).append(CLd)
    put(B12,'balls at knee cap (knee >= 90)',s,int((dd.knee>=90).sum())); put(B12,'bowlers with a knee-capped ball',s,dd[dd.knee>=90][col].nunique())
    put(B12,'balls with elbow at 14',s,int((dd['Release.ElbowFlexion']==14).sum())); put(B12,'of balls with elbow value',s,int(dd['Release.ElbowFlexion'].notna().sum()))
    put(B12,'measures with 10+ balls at their max or min (count)',s,len(CLd))
    for _,r_ in CLd.sort_values('n_at_limit',ascending=False).head(14).iterrows(): put(B12,f'at limit: {r_.measure} ({r_.end} = {r_.value:g})',s,f'{r_.n_at_limit} of {r_.n}')
    dk=dd[dd.knee<90].copy(); bk=btab(dk,col)
    put(B12,'knee-capped balls removed: balls',s,len(dk)); put(B12,'knee-capped removed: bowlers',s,len(bk))
    mk=smf.ols('sp~jump+knee+trunk+armpos+C(ws)',bk).fit()
    for k in ['jump','knee','trunk','armpos']: put(B12,f'OLS coef {k} (knee-capped removed)',s,mk.params[k]); put(B12,f'OLS p {k} (knee-capped removed)',s,mk.pvalues[k])
    mk3=smf.ols('sp~jump+knee+trunk+C(ws)',bk).fit()
    put(B12,'OLS no armpos: knee p (knee-capped removed)',s,mk3.pvalues['knee']); put(B12,'OLS no armpos: trunk p (knee-capped removed)',s,mk3.pvalues['trunk'])
    r_,p_,n_=crho(bk.jump,bk.sp,bk.ws); put(B12,'jump rho (knee-capped removed)',s,r_)
B11='11 Speed over a session'
def sess(dd):
    x=dd.sort_values(['session_id','idx']).copy(); x['ord']=x.groupby('session_id').cumcount()+1; x['n']=x.groupby('session_id').idx.transform('size'); x=x[x.n>=5]
    return pd.DataFrame([dict(session_id=u,slope=stats.linregress(z.ord,z.sp)[0]) for u,z in x.groupby('session_id')])
for k,dd in [('D',d),('A',d),('C',d[~d.ambiguous_name])]:
    S=sess(dd)
    put(B11,'sessions with 5+ balls',k,len(S)); put(B11,'positive slopes',k,int((S.slope>0).sum())); put(B11,'median slope (km/h per ball)',k,S.slope.median())
for m_ in R[B11].values(): m_['B']=m_['A']
B13='13 Sensitivity to ball handling'
NEW_LAB='fastest 3 per bowler (Worthington-matched selection)'
def loo2(b):
    x=b.dropna(subset=['sp','jump']); y=x.sp.values; pr=[]
    for i in range(len(x)):
        try: pr.append(smf.ols('sp~jump+C(ws)',x.drop(x.index[i])).fit().predict(x.iloc[[i]]).iloc[0])
        except Exception: pr.append(np.nan)
    pr=np.array(pr); ok=~np.isnan(pr)
    return 1-((y[ok]-pr[ok])**2).sum()/((y[ok]-y[ok].mean())**2).sum()
def sens(x,col,agg):
    b=x.groupby(col).agg(ws=('ws','first'),sp=('sp',agg),jump=('jump',agg),knee=('knee',agg),trunk=('trunk',agg)); b['n']=x.groupby(col).size()
    r=crho(b.jump,b.sp,b.ws)[0]; m=smf.ols('sp~jump+knee+trunk+C(ws)',b).fit()
    bd=b[(b.sp>=90)&(b.sp<=115)]; rb=crho(bd.jump,bd.sp,bd.ws)[0]
    return dict(nb=len(b),nballs=len(x),rho=r,rband=rb,nband=len(bd),kp=m.pvalues['knee'],tp=m.pvalues['trunk'],loo=loo2(b))
for sc_,col_ in [('D','person_D'),('A','person_53')]:
    da=d_all.copy(); da['t2']=t2flags(da,col_).values
    dm=da[~da.t1]; ds=dm.sort_values('sp',ascending=False,kind='mergesort')
    V=[('(a) main: tier 1 dropped, means',dm,'mean'),('(b) tier 1 dropped, bowler medians',dm,'median'),('(c) no tier 1 rule, means',da,'mean'),
       ('(d) tier 1 and tier 2 dropped, means',da[~(da.t1|da.t2)],'mean'),('(e) fastest 3 per bowler (Worthington-matched selection), mean',ds.groupby(col_).head(3),'mean'),('(f) fastest ball only',ds.groupby(col_).head(1),'mean')]
    for lab,x,agg in V:
        q=sens(x,col_,agg); k=lab.split(')')[0]+')'
        put(B13,k+' '+lab[4:]+': bowlers / balls',sc_,f"{q['nb']} / {q['nballs']}"); put(B13,k+' jump rho (workshop-centred)',sc_,q['rho'])
        put(B13,k+' jump rho in 90-115 band (band n)',sc_,f"{q['rband']:.2f} ({q['nband']})"); put(B13,k+' OLS knee p',sc_,q['kp']); put(B13,k+' OLS trunk p',sc_,q['tp']); put(B13,k+' LOO R2 speed ~ jump + ws',sc_,q['loo'])
    put(B13,'tier 2 threshold note',sc_,'3.5 robust SD; Leys et al. 2013 suggest 2.5, so tier 2 here is lenient')
    f35=da[~da.t1][['t2']]; f25=t2flags(da,col_,2.5).values
    put(B13,'tier 2 flags at 3.5 (balls / bowlers, beyond tier 1)',sc_,f"{int((da.t2&~da.t1).sum())} / {da[da.t2&~da.t1][col_].nunique()}")
    put(B13,'tier 2 flags at 2.5 (balls / bowlers, beyond tier 1)',sc_,f"{int((f25&~da.t1.values).sum())} / {da[f25&~da.t1.values][col_].nunique()}")
# ================= BLOCK 14: session pattern =================
def _pbsf(ps,k):
    pm=np.array([1.0])
    for p in ps: pm=np.convolve(pm,[1-p,p])
    return float(pm[k:].sum())
def block14(dd):
    x=dd.sort_values(['session_id','idx']).copy()
    x['o']=x.groupby('session_id').cumcount(); x['n']=x.groupby('session_id').idx.transform('size')
    x['dev']=x.speed_kmph-x.groupby('session_id').speed_kmph.transform('mean')
    x4=x[x.n>=4]; res={}
    rows=[]
    for o_,z in x4.groupby('o'):
        if len(z)<8: continue
        se=z.dev.std()/np.sqrt(len(z)); h=stats.t.ppf(.975,len(z)-1)*se; rows.append((o_+1,z.dev.mean(),len(z),z.dev.mean()-h,z.dev.mean()+h))
    res['a']=rows
    pos=x4.groupby('session_id').apply(lambda z:(int(np.argmin(z.speed_kmph.values)),int(np.argmax(z.speed_kmph.values)),len(z)))
    ns=np.array([p[2] for p in pos]); _u=dd.copy(); _u['ord']=_u.groupby('session_id').idx.rank(method='first'); _u['nn']=_u.groupby('session_id').idx.transform('size'); _u=_u[_u.nn>=4]
    obs=int((_u.groupby('session_id').speed_kmph.idxmin()==_u.groupby('session_id').ord.idxmin()).sum()); ps=1.0/ns
    res['b']=(obs,len(pos),float(ps.sum()),_pbsf(ps,obs))
    th=pd.cut(pd.Series([(p[1]+1)/p[2] for p in pos]),[0,1/3,2/3,1.01]).value_counts().sort_index().tolist(); res['c']=th
    sl=[]
    for u,z in x[x.n>=5].groupby('session_id'):
        r=stats.linregress(z.o,z.speed_kmph); h=stats.t.ppf(.975,len(z)-2)*r.stderr; sl.append((r.slope,r.slope-h,r.slope+h))
    sl=np.array(sl); res['d']=(len(sl),int((sl[:,0]>0).sum()),float(np.median(sl[:,0])),int(((sl[:,1]>0)|(sl[:,2]<0)).sum()))
    g=x.groupby('session_id').size(); res['e']=(int(g.median()),int(g.max()),len(g),len(x))
    return res
B14R={s_:block14(d) for s_ in ['D','A']}
_same=(B14R['D']==B14R['A'])
B14_MD=['## 14 Session pattern','','Captures are sessions of balls bowled in order (session_id, ordered by idx). Speed is relative to the capture\'s own mean. Schemes D and A use the same balls and captures, so '+('their results are identical and are shown once.' if _same else 'they are shown separately.'),'']
for s_ in (['D and A'] if _same else ['D','A']):
    r=B14R['D' if s_=='D and A' else s_]
    B14_MD+=[f'### Scheme {s_}','','**(a) Speed relative to own capture mean by ball number (captures of 4 or more balls; ball numbers with at least 8 balls)**','','| Ball number | Mean (km/h) | n | 95% CI |','|---|---|---|---|']
    for o_,m_,n_,lo,hi in r['a']: B14_MD.append(f'| {o_} | {m_:+.2f} | {n_} | {lo:+.2f} to {hi:+.2f} |')
    b=r['b']; c=r['c']; dd_=r['d']; e=r['e']
    B14_MD+=['',f'**(b) First ball slowest of its capture (captures of 4 or more balls):** {b[0]} of {b[1]} captures; expected by chance {b[2]:.1f} (sum of 1/n); exact Poisson-binomial p (at least this many) {_pf(b[3])}. Ties for slowest are resolved by data order.','',
    f'**(c) Position of the fastest ball:** first third {c[0]}, middle third {c[1]}, last third {c[2]} (of {sum(c)} captures).','',
    f'**(d) Per-capture linear slope of speed on ball order (captures of 5 or more balls):** n {dd_[0]}; positive {dd_[1]}; median {dd_[2]:+.2f} km/h per ball; 95% interval excludes zero in {dd_[3]}.','',
    f'**(e)** Captures are a median of {e[0]} balls and a maximum of {e[1]} ({e[2]} captures, {e[3]} balls), so fatigue across a spell cannot be studied.','']
print('\nBLOCK14',B14R)

# ================= BLOCK 15: rhythm robustness =================
def _ols_p(x,k,extra=''):
    m=smf.ols(f'sp~jump+{k}{extra}+C(ws)',x).fit(); return m
def _sp_partial(x):
    t=x[['sp','jump','len_cv','ws']].dropna().copy()
    for c in ['sp','jump','len_cv']: t['r_'+c]=t[c].rank()
    Xc=pd.get_dummies(t.ws,drop_first=True).astype(float); Xc['rj']=t.r_jump; Xc['c']=1.0
    def res(y): 
        b=np.linalg.lstsq(Xc.values,y.values,rcond=None)[0]; return y.values-Xc.values@b
    ra,rb=res(t.r_sp),res(t.r_len_cv); r=np.corrcoef(ra,rb)[0,1]; df=len(t)-Xc.shape[1]-1
    tt=r*np.sqrt(df/(1-r*r)); return r,2*stats.t.sf(abs(tt),df),len(t)
B15R={}; B15_MD=['## 15 Rhythm robustness','','Uneven stride-length build (len_cv, as in block 8: SD of the step-to-step change in stride length over the last six strides; ball value, then bowler mean), bowlers with 4 or more balls. Model: speed ~ approach speed (jump) + len_cv + workshop, one row per bowler, OLS. "p beyond run-up" is the p for len_cv in that model.','']
for s_,col_ in [('D','person_D'),('A','person_53')]:
    g=d.groupby(col_).agg(ws=('ws','first'),n=('sp','size'),sp=('sp','mean'),jump=('jump','mean'),len_cv=('len_cv','mean'))
    g=g[g.n>=4].dropna(subset=['len_cv','sp','jump']); r={}
    m=_ols_p(g,'len_cv'); rho,prho,n=crho(g.len_cv,g.sp,g.ws)
    r['a']=(len(g),rho,prho,m.params['len_cv'],m.pvalues['len_cv'])
    order=g.len_cv.sort_values(ascending=False).index
    r['b']=[]
    for k in (1,2,3):
        x=g.drop(order[:k]); mk=_ols_p(x,'len_cv'); rk,pk,nk=crho(x.len_cv,x.sp,x.ws)
        r['b'].append((k,len(x),rk,pk,mk.params['len_cv'],mk.pvalues['len_cv']))
    ps=[];cs=[]
    for i in g.index:
        mk=_ols_p(g.drop(i),'len_cv'); ps.append(mk.pvalues['len_cv']); cs.append(mk.params['len_cv'])
    ps=np.array(ps); r['c']=(ps.min(),ps.max(),int((ps>0.05).sum()),len(ps),min(cs),max(cs))
    cd=m.get_influence().cooks_distance[0]; thr=4/len(g)
    r['d']=(int((cd>thr).sum()),thr,float(cd.max()),bool(g.index[int(np.argmax(cd))]==order[0]))
    r['e']=_sp_partial(g)
    gl=g.copy(); gl['llen']=np.log(gl.len_cv); ml=_ols_p(gl,'llen'); r['f']=(ml.params['llen'],ml.pvalues['llen'])
    # ball level
    x=d[d[col_].isin(g.index)].dropna(subset=['len_cv']).copy()
    x=x[x.groupby(col_).sp.transform('size')>=4]
    xp=_prep(x,col_); xp['len_cv_b']=xp.groupby('bid').len_cv.transform('mean'); xp['len_cv_w']=xp.len_cv-xp.len_cv_b
    r0=_fit(F1,xp,C1); r1=_fit(F1+' + len_cv_b + len_cv_w',xp,C1+['len_cv'])
    r['g']=(r1['nb'],r1['n'],r1['co'].loc['len_cv_b'],r1['co'].loc['len_cv_w'],r1['co'].loc['jump_b'],r0['co'].loc['jump_b'],r1['note'])
    if s_=='D':
        bb=None
        for p_ in g.index:
            for q_ in g.index:
                if abs(d[d.person_D==p_].runup.mean()-d[d.person_D==q_].runup.mean())<=0.3 and g.len_cv[p_]<g.len_cv[q_]:
                    sc=g.len_cv[q_]-g.len_cv[p_]
                    if bb is None or sc>bb[0]: bb=(sc,p_,q_)
        BRANK=int(list(order).index(bb[2]))+1; print('F8 Bowler B rank by len_cv',BRANK); B15_MD.insert(2,f'The F8 "Bowler B" ranks number {BRANK} by len_cv among the {len(g)} scheme D bowlers here; "top 1, 2, 3" below drop the bowlers with the highest len_cv in turn.'); B15_MD.insert(3,'')
    B15R[s_]=r
    # verdict
    a=r['a'];allp=[a[4],r['b'][2][5],r['e'][1],r['f'][1]]
    if a[4]>=0.05: v='not supported'
    elif max(allp)<0.05 and r['c'][2]==0: v='robust'
    else: v='fragile'
    r['verdict']=v
    L=B15_MD
    L+=[f'### Scheme {s_}',f'**(a) All bowlers:** n {a[0]}; rho with speed (workshop-centred) {a[1]:+.2f}, p {_pf(a[2])}; len_cv coefficient {a[3]:+.1f} km/h per unit, p beyond run-up {_pf(a[4])}.','',
        '**(b) Dropping the bowlers with the highest len_cv**','','| Dropped | n | rho | rho p | len_cv coef | p beyond run-up |','|---|---|---|---|---|---|']
    for k,nk,rk,pk,ck,ppk in r['b']: L.append(f'| top {k} | {nk} | {rk:+.2f} | {_pf(pk)} | {ck:+.1f} | {_pf(ppk)} |')
    c=r['c']; dd_=r['d']; e=r['e']; f_=r['f']; gg=r['g']
    L+=['',f'**(c) Leave one bowler out ({c[3]} fits):** p beyond run-up ranges from {_pf(c[0])} to {_pf(c[1])}; coefficient from {c[4]:+.1f} to {c[5]:+.1f}; {c[2]} of {c[3]} p values exceed 0.05.','',
        f"**(d) Cook's distance (model in a):** {dd_[0]} bowlers above 4/n ({dd_[1]:.3f}); largest {dd_[2]:.2f}; the largest belongs to the highest len_cv bowler: {'yes' if dd_[3] else 'no'}.",'',
        f'**(e) Rank-based partial correlation** of len_cv with speed, controlling for jump and workshop: r {e[0]:+.2f}, p {_pf(e[1])} (n {e[2]}).','',
        f'**(f) Log(len_cv):** coefficient {f_[0]:+.1f} km/h per log unit, p beyond run-up {_pf(f_[1])}.','',
        f'**(g) Ball level (M1 plus len_cv_b and len_cv_w; {gg[0]} bowlers, {gg[1]} balls; {gg[6]}):** len_cv_b {gg[2].coef:+.2f} km/h per unit (95% CI {gg[2].lo:.2f} to {gg[2].hi:.2f}, p {_pf(gg[2].p)}); len_cv_w {gg[3].coef:+.2f} (95% CI {gg[3].lo:.2f} to {gg[3].hi:.2f}, p {_pf(gg[3].p)}). jump_b is {gg[4].coef:.1f} with the terms added and {gg[5].coef:.1f} without.','']
    why=[]
    if a[4]<0.05:
        if r['b'][2][5]>=0.05: why.append(f"it loses significance with the top 3 removed (p {_pf(r['b'][2][5])})")
        if r['b'][0][5]>=0.05: why.append(f"it loses significance with the top 1 removed (p {_pf(r['b'][0][5])})")
        if c[2]>0: why.append(f'{c[2]} of {c[3]} leave-one-out p values exceed 0.05')
        if e[1]>=0.05: why.append(f'the rank-based version is not significant (p {_pf(e[1])})')
        if f_[1]>=0.05: why.append(f'the log version is not significant (p {_pf(f_[1])})')
    txt={'robust':'significant in every check, so it does not depend on one or two bowlers.','fragile':'significant in the full sample and it survives dropping one or two bowlers and every leave-one-out fit, but it does not hold in every check ('+('; '.join(why) if why else 'see above')+'), so the evidence is thin and rests on the few bowlers with the most uneven strides.','not supported':f'not significant beyond run-up in the full sample (p {_pf(a[4])}).'}[v]
    L+=[f'**Verdict, scheme {s_}: {v}.** The uneven stride build link with speed beyond run-up is {txt}','']
pd.DataFrame([dict(scheme=s,n=r['a'][0],rho=r['a'][1],rho_p=r['a'][2],coef=r['a'][3],p=r['a'][4],p_drop1=r['b'][0][5],p_drop2=r['b'][1][5],p_drop3=r['b'][2][5],loo_pmin=r['c'][0],loo_pmax=r['c'][1],loo_n_gt05=r['c'][2],cook_n_above=r['d'][0],cook_max=r['d'][2],spearman_partial_r=r['e'][0],spearman_p=r['e'][1],log_coef=r['f'][0],log_p=r['f'][1],ball_len_cv_b=r['g'][2].coef,ball_len_cv_b_p=r['g'][2].p,ball_len_cv_w=r['g'][3].coef,ball_len_cv_w_p=r['g'][3].p,verdict=r['verdict']) for s,r in B15R.items()]).to_csv(OUT+'/15_Rhythm_robustness.csv',index=False)
print('\nBLOCK15'); print(pd.read_csv(OUT+'/15_Rhythm_robustness.csv').T.to_string())

B15_MD_PLACEHOLDER=1
# ================= BLOCK 16: front-foot plant angle (exploratory) =================
CAND=[c for c in ['FrontFootContact.StrideAngle','FrontFootContact.BackFootFrontFootContactAngle','FrontFootContact.ShinLeadAngle','BackFootContact.ShinLeadAngle'] if c in d.columns]
MISSING=[c for c in ['FrontFootContact.ShinLeadAngle'] if c not in d.columns]
B16=[]
for s_,col_ in [('D','person_D'),('A','person_53')]:
    for c in CAND:
        v=pd.to_numeric(d[c],errors='coerce'); ok=v.notna(); dd=d[ok].copy(); dd['v']=v[ok]
        mx,mn=dd.v.max(),dd.v.min(); smx=(dd.v==mx).mean(); smn=(dd.v==mn).mean()
        t=dd[['v','ws',col_]].rename(columns={col_:'bowler'})
        try:
            mm=_MM('v~C(ws)',t,groups=t.bowler).fit(reml=True); vb=mm.cov_re.iloc[0,0]; icc=vb/(vb+mm.scale)
        except Exception: icc=np.nan
        b=dd.groupby(col_).agg(ws=('ws','first'),sp=('sp','mean'),runup=('runup','mean'),v=('v','mean'),n=('sp','size'))
        rho,p,n=crho(b.v,b.sp,b.ws); mo=smf.ols('sp~runup+v+C(ws)',b).fit()
        B16.append(dict(scheme=s_,measure=c,balls=len(dd),bowlers=len(b),median=dd.v.median(),p5=dd.v.quantile(.05),p95=dd.v.quantile(.95),min=mn,max=mx,share_at_max=smx,share_at_min=smn,icc1=icc,rho_ws_centred=rho,rho_p=p,coef_beyond_runup=mo.params['v'],p_beyond_runup=mo.pvalues['v']))
B16d=pd.DataFrame(B16); B16d.to_csv(OUT+'/16_Front_foot_plant_angle.csv',index=False); print('\nBLOCK16 missing',MISSING); print(B16d.round(3).to_string())
B16_MD=['## 16 Front-foot plant angle (exploratory)','','Worthington (2010) plant angle: the angle between the downward vertical and the line from front hip to ankle centre, projected on a vertical plane at front foot contact (27.3 to 43.0 degrees, mean 36.3, SD 3.9); faster elite bowlers had a larger angle (r 0.52, p 0.018, n 20). The suit does not report that angle. Candidates are listed below with the suit attribute descriptions held in our attribute table (these are inferred descriptions, not manufacturer definitions): FrontFootContact.StrideAngle ("delivery-stride angle"), FrontFootContact.BackFootFrontFootContactAngle ("angle between back- and front-foot placements"), BackFootContact.ShinLeadAngle ("back-shin angle"). FrontFootContact.ShinLeadAngle '+('is not in the data, so the shin-lead candidate is the back foot one only.' if MISSING else 'is in the data.'),'','Single-ball ICC as in block 4; rho is workshop-centred, bowler means; p beyond run-up is the p for the measure in speed ~ run-up + measure + workshop (bowler level). Exploratory, not in the main model.','']
for s_ in ['D','A']:
    B16_MD+=[f'### Scheme {s_}','','| Measure | Balls / bowlers | Median (5th to 95th) | Min / max | Share at min / at max | ICC(1) | rho with speed (p) | p beyond run-up |','|---|---|---|---|---|---|---|---|']
    for _,r in B16d[B16d.scheme==s_].iterrows():
        B16_MD.append(f"| {r.measure} | {r.balls} / {r.bowlers} | {r['median']:.1f} ({r.p5:.1f} to {r.p95:.1f}) | {r['min']:.1f} / {r['max']:.1f} | {r.share_at_min:.1%} / {r.share_at_max:.1%} | {r.icc1:.2f} | {r.rho_ws_centred:+.2f} ({_pf(r.rho_p)}) | {_pf(r.p_beyond_runup)} |")
    B16_MD.append('')
B16_MD+=['**Verdict.** None of the three available candidates is a usable stand-in for Worthington\'s plant angle. Each is a different angle from the hip-to-ankle line against the vertical: the stride angle and the back-foot to front-foot angle describe foot placement relative to the line of delivery, and the shin lead angle is measured at back foot contact, not front foot contact. The suit has no front foot contact shin lead angle in this data, which would have been the nearest relative. All three are repeatable from ball to ball (single-ball ICC 0.58 to 0.64), so they are stable bowler traits, but none relates to speed once workshop is accounted for (rho within about -0.2 to +0.04, all p above 0.19; p beyond run-up above 0.34). Few values sit at a limit (at most about 1% at either end). The thesis effect (r 0.52, n 20 elite bowlers) is therefore neither confirmed nor ruled out here; this is exploratory and nothing from block 16 goes into the main model.','']

# ================= BLOCK 17: sequence output =================
def block17():
    """Kinematic sequence order and peak sizes. Fixed seeds (17xx). Reads globals d, AD, OUT; changes none."""
    from scipy import stats as _st
    import itertools as _it
    rows=[]
    def row(sec,st,met,val,n=None,note=''): rows.append(dict(section=sec,set=st,metric=met,value=val,n=n,note=note))
    FL=['textbook','arm_before_hip','arm_last','arm_first','hip_first','hip_before_back','back_before_shoulder','shoulder_before_arm']
    ALLORD=[''.join(p) for p in _it.permutations('HBSA')]
    raw=load_raw()[0]
    grp=raw['group'].astype(str)
    isw=grp.isin(WS4).values
    raw['ws17']=grp
    raw.loc[~isw,'ws17']=list(grp[~isw])
    def parse(v):
        try: return [float(a) for a in ast.literal_eval(str(v)) if a is not None]
        except Exception: return []
    ks_=raw['General.KinematicSequenceSpeeds'].apply(parse)
    for i,sg in enumerate('HBSA'): raw['pk'+sg]=ks_.apply(lambda v:v[i] if len(v)>i else np.nan)
    raw['ord17']=raw['General.KinematicSequenceOrder']
    raw['sp']=raw.speed_kmph; raw['jump']=raw['Jump.StrideSpeed']/100
    raw['fl_max']=raw['RunUp.FlightTimes'].apply(_mx)
    def addflags(df):
        o=df['ord17'].astype(str); pos={l:o.str.find(l) for l in 'HBSA'}
        F=pd.DataFrame(index=df.index)
        F['textbook']=(o=='HBSA'); F['arm_before_hip']=pos['A']<pos['H']; F['arm_last']=o.str[3]=='A'; F['arm_first']=o.str[0]=='A'; F['hip_first']=o.str[0]=='H'
        F['hip_before_back']=pos['H']<pos['B']; F['back_before_shoulder']=pos['B']<pos['S']; F['shoulder_before_arm']=pos['S']<pos['A']
        return pd.concat([df,F.astype(float)],axis=1)
    W=raw[isw].copy()
    W['person_D']=[PD_MAP[k_] for k_ in zip(W.session_id,W.idx)]
    N0=len(W)
    okru=(W['General.MaxRunUpSpeed']>=300)&(W['General.MaxRunUpSpeed']<=900); okjs=(W['Jump.StrideSpeed']>=300)&(W['Jump.StrideSpeed']<=900)
    n_ru=int((~okru).sum()); n_js=int((~okjs).sum()); n_app=int((~(okru&okjs)).sum())
    W1=W[okru&okjs]
    n_fl=int((W1.fl_max>1000).sum()); W2=W1[~(W1.fl_max>1000)]
    n_spd=int((W2.sp.notna()&~W2.sp.between(60,160)).sum()); W3=W2[~(W2.sp.notna()&~W2.sp.between(60,160))]
    S2=addflags(W3.copy())
    SEC='sets'
    row(SEC,'S2','workshop balls before rules',N0,N0,'all four workshop groups, matched and unmatched to app speed')
    row(SEC,'S2','removed by approach-speed rule (run-up or stride speed outside 3 to 9 m/s)',n_app,N0,f'run-up outside range {n_ru}, stride outside range {n_js}')
    row(SEC,'S2','removed by tier 1 flight time rule (max run-up flight time > 1000 ms), after approach rule',n_fl,len(W1),'')
    row(SEC,'S2','removed by tier 1 speed rule (speed outside 60-160 km/h, only where speed exists), after the two rules above',n_spd,len(W2),'unmatched balls have no speed so the rule cannot apply to them')
    row(SEC,'S2','balls kept',len(S2),len(S2),'')
    S2m=S2[S2.sp.notna()]; S3=S2[S2.sp.isna()].copy()
    S1=d.copy(); S1['ord17']=S1['General.KinematicSequenceOrder']; S1=addflags(S1)
    for i,sg in enumerate('HBSA'): S1['pk'+sg]=S1['SEQ_peak'+str(i+1)]
    k1=set(zip(S1.session_id,S1.idx)); k2=set(zip(S2m.session_id,S2m.idx))
    chk=(k1==k2) and bool(S1.set_index(['session_id','idx']).person_D.sort_index().equals(S2m.set_index(['session_id','idx']).person_D.sort_index()))
    row(SEC,'S1','check: S1 equals matched part of S2 (same balls, same scheme D IDs)',bool(chk),len(S1),'')
    S4={}
    for lab in ['G3','G1','G2']:
        t=addflags(raw[(raw.ws17==lab)].copy()); S4[lab]=t
        okt=((t['General.MaxRunUpSpeed']>=300)&(t['General.MaxRunUpSpeed']<=900)&(t['Jump.StrideSpeed']>=300)&(t['Jump.StrideSpeed']<=900))&~(t.fl_max>1000)
        row(SEC,'S4 '+lab,'balls that would fail approach-speed or flight-time rules (kept, rules not applied to S4)',int((~okt).sum()),len(t),'')
    def base(st,df):
        row(SEC,st,'balls',len(df),len(df)); row(SEC,st,'capture sessions',df.session_id.nunique(),len(df))
        row(SEC,st,'bowlers (scheme D)',df.person_D.nunique(),len(df))
    base('S1',S1); base('S2',S2); base('S3',S3)
    for lab,t in S4.items():
        nb=t.person_53.nunique() if t.person_53.notna().any() else 'no ID'
        row(SEC,'S4 '+lab,'balls',len(t),len(t)); row(SEC,'S4 '+lab,'capture sessions',t.session_id.nunique(),len(t))
        row(SEC,'S4 '+lab,'bowlers (capture-ID scheme A, no scheme D for this group)',nb,len(t))
    # ---------- (a) ----------
    SA='a order'
    CTX={'G2':'descriptive only, very small. Reported level: highest level of bowlers, above the workshop bowlers',
         'G1':'descriptive only, very small. Reported level: club to semi-professional level, above the workshop bowlers',
         'G3':'descriptive only, very small. Level not stated'}
    def desc(sec,st,df,note='',ci=False,chi=False,seed=0):
        n=len(df); nc=df.session_id.nunique()
        row(sec,st,'n balls',n,n,note); row(sec,st,'n capture sessions',nc,n,note)
        for m in FL: row(sec,st,'share '+m,df[m].mean() if n else np.nan,n,note)
        row(sec,st,'distinct orders seen (of 24)',df.ord17.nunique(),n,note)
        if ci:
            rng=np.random.default_rng(1700+seed)
            g=df.groupby('session_id'); cnt=g[FL].sum().values; nn=g.size().values; k=len(nn)
            ix=rng.integers(0,k,(2000,k)); s=cnt[ix].sum(1)/nn[ix].sum(1)[:,None]
            lo,hi=np.percentile(s,[2.5,97.5],axis=0)
            for j,m in enumerate(FL):
                row(sec,st,'share '+m+' 95% CI low (cluster bootstrap over capture sessions, 2000 draws)',lo[j],n,note); row(sec,st,'share '+m+' 95% CI high',hi[j],n,note)
        if chi:
            c=df.ord17.value_counts().reindex(ALLORD).fillna(0).values
            r=_st.chisquare(c); row(sec,st,'chi-square vs equal frequencies, 24 orders (chi2)',r.statistic,n,'df 23, expected %.2f per order'%(n/24)); row(sec,st,'chi-square p',r.pvalue,n,'df 23')
    S1['wsx']=S1.ws; S2['wsx']=S2.ws17; S3['wsx']=S3.ws17
    desc(SA,'S1',S1,ci=True,chi=True,seed=1); desc(SA,'S2',S2,ci=True,chi=True,seed=2); desc(SA,'S3',S3)
    for lab,t in S4.items(): desc(SA,'S4 '+lab,t,CTX[lab])
    for wsn in sorted(S1.ws.unique()):
        desc(SA,'S1 '+wsn,S1[S1.wsx==wsn]); desc(SA,'S2 '+wsn,S2[S2.wsx==wsn])
    # ---------- (b) ----------
    SB='b repeatability'
    def vars_(df):
        o=df.ord17.astype(str)
        return {'full order string':pd.factorize(o)[0],'first letter':pd.factorize(o.str[0])[0],'last letter':pd.factorize(o.str[3])[0],'arm-before-hip flag':df.arm_before_hip.astype(int).values,'textbook flag':df.textbook.astype(int).values}
    def repeat(st,df,cl,seed,unit):
        V=vars_(df); cc=pd.factorize(df[cl])[0]; ncl=cc.max()+1; sz=np.bincount(cc); tot=(sz*(sz-1)/2).sum()
        wsg=pd.factorize(df['wsx'])[0]; gix=[np.where(wsg==g)[0] for g in range(wsg.max()+1)]
        def stat(v,p=None):
            vv=v if p is None else v[p]; K=vv.max()+1; c=np.bincount(cc*K+vv,minlength=ncl*K); return (c*(c-1)/2).sum()/tot
        obs={k:stat(v) for k,v in V.items()}; rng=np.random.default_rng(1710+seed); B=2000; sh={k:np.empty(B) for k in V}
        for b_ in range(B):
            p=np.arange(len(df))
            for ix in gix: p[ix]=rng.permutation(ix)
            for k,v in V.items(): sh[k][b_]=stat(v,p)
        for k in V:
            row(SB,st,k+': observed share of same-'+unit+' pairs that agree',obs[k],len(df),f'{int(tot)} pairs, {ncl} {unit}s'); row(SB,st,k+': mean over 2000 shuffles',sh[k].mean(),len(df),'shuffled across balls within the same workshop')
            row(SB,st,k+': permutation p (share of shuffles at or above observed)',float((sh[k]>=obs[k]-1e-12).mean()),len(df),'')
    repeat('S1 within capture session',S1,'session_id',1,'capture session'); repeat('S2 within capture session',S2,'session_id',2,'capture session'); repeat('S1 within bowler (scheme D)',S1,'person_D',3,'bowler')
    gb=S1.groupby('person_D').filter(lambda z:len(z)>=4)
    tops=[];maj=[]
    for _,z in gb.groupby('person_D'):
        tops.append(z.ord17.value_counts().iloc[0]/len(z)); p_=z.arm_before_hip.mean(); maj.append(max(p_,1-p_))
    PB='S1 per bowler (scheme D, 4+ balls)'
    row(SB,PB,'bowlers with 4+ balls',len(tops),len(gb))
    row(SB,PB,'median share of balls on the bowler\'s most common order',float(np.median(tops)),len(gb),'')
    row(SB,PB,'median share with arm-before-hip at the bowler\'s majority state',float(np.median(maj)),len(gb),'')
    # ---------- (c) and (d) ----------
    def cen_(v,w):
        m=np.bincount(w,weights=v)/np.bincount(w); return v-m[w]
    def srho(x,y,w): r=_st.spearmanr(cen_(x,w),cen_(y,w)); return r[0],r[1]
    def brho(x,y,w,seed):
        rng=np.random.default_rng(1720+seed); n=len(x); o=np.empty(2000)
        for i in range(2000):
            ix=rng.integers(0,n,n); o[i]=_st.spearmanr(cen_(x[ix],w[ix]),cen_(y[ix],w[ix]))[0]
        return np.nanpercentile(o,2.5),np.nanpercentile(o,97.5),int(np.isnan(o).sum())
    bt=S1.groupby('person_D').agg(ws=('ws','first'),sp=('sp','mean'),jump=('jump','mean'),n=('sp','size'),**{m:(m,'mean') for m in FL},**{'pk'+s:('pk'+s,'mean') for s in 'HBSA'}).reset_index(drop=True)
    wc=pd.factorize(bt.ws)[0]; SC='c order vs pace'; SD_='d peaks'; fam=[]; BL='S1 bowler level (scheme D)'
    def pace(sec,name,x,seed):
        bx=bt.assign(x=x); r,p=srho(x.values,bt.sp.values,wc); lo,hi,nn=brho(x.values,bt.sp.values,wc,seed)
        try: po=smf.ols('sp~jump+x+C(ws)',bx).fit().pvalues['x']
        except Exception: po=np.nan
        nz=int((x==0).sum()); ties=len(x)-x.nunique()
        row(sec,BL,name+': Spearman rho with ball speed (workshop-centred)',r,len(bt),f'{ties} tied bowler values, {nz} bowlers at zero'); row(sec,BL,name+': Spearman p',p,len(bt),'')
        row(sec,BL,name+': bootstrap 95% CI low (resample bowlers, 2000)',lo,len(bt),f'{nn} draws undefined' if nn else ''); row(sec,BL,name+': bootstrap 95% CI high',hi,len(bt),'')
        row(sec,BL,name+': p beyond approach speed (OLS speed ~ jump + measure + workshop)',po,len(bt),'')
        fam.append((sec,name,p))
    for j,(m,lab) in enumerate([('arm_before_hip','share of balls arm before hip'),('textbook','share of balls textbook HBSA'),('arm_last','share of balls arm last'),('hip_first','share of balls hip first')]):
        pace(SC,lab,bt[m],j)
    x=S1.copy(); x['dev']=x.sp-x.groupby('person_D').sp.transform('mean'); cg=pd.factorize(x.person_D)[0]
    BLL='S1 ball level within bowler'
    a1=x[x.arm_before_hip==1].dev.mean(); a0=x[x.arm_before_hip==0].dev.mean()
    mo=smf.ols('dev~arm_before_hip',x).fit(cov_type='cluster',cov_kwds={'groups':cg})
    row(SC,BLL,'mean speed difference from bowler mean, arm before hip minus not (km/h)',a1-a0,len(x),f'{int((x.arm_before_hip==1).sum())} balls with, {int((x.arm_before_hip==0).sum())} without')
    row(SC,BLL,'cluster-robust p (clusters = bowlers)',mo.pvalues['arm_before_hip'],len(x),'OLS of deviation on flag, SE clustered by bowler')
    x['abh_b']=x.groupby('person_D').arm_before_hip.transform('mean'); x['abh_w']=x.arm_before_hip-x.abh_b
    try:
        mm=smf.mixedlm('sp~C(ws)+abh_b+abh_w',x,groups=x.person_D).fit(reml=True)
        row(SC,BLL,'mixed model within-bowler coefficient abh_w (km/h)',mm.params['abh_w'],len(x),'random intercept by bowler, as block 3'); row(SC,BLL,'mixed model p for abh_w',mm.pvalues['abh_w'],len(x),'')
    except Exception as e: row(SC,BLL,'mixed model','fail',len(x),str(e)[:40])
    for s in 'HBSA':
        c='pk'+s
        for wsn in sorted(S1.ws.unique()):
            z=S1[S1.ws==wsn][c]; row(SD_,'S1 '+wsn,f'{s} peak median (deg/s)',z.median(),len(z)); row(SD_,'S1 '+wsn,f'{s} peak min',z.min(),len(z)); row(SD_,'S1 '+wsn,f'{s} peak max',z.max(),len(z))
    pkm=S1[['pkH','pkB','pkS','pkA']].values
    row(SD_,'S1','share of balls where arm peak is the largest (strictly)',float((pkm[:,3]>pkm[:,:3].max(1)).mean()),len(S1),f'{int((pkm[:,3]==pkm[:,:3].max(1)).sum())} balls tie for largest')
    row(SD_,'S1','share of balls with sizes rising strictly H<B<S<A',float(((pkm[:,0]<pkm[:,1])&(pkm[:,1]<pkm[:,2])&(pkm[:,2]<pkm[:,3])).mean()),len(S1),'')
    row(SD_,'S1','balls with a missing peak value',int(np.isnan(pkm).any(1).sum()),len(S1),'')
    for j,s in enumerate('HBSA'):
        c='pk'+s; t=S1[[c,'ws','person_D']].dropna().rename(columns={c:'v'})
        try:
            mx=smf.mixedlm('v~C(ws)',t,groups=t.person_D).fit(reml=True); vb=mx.cov_re.iloc[0,0]; icc=vb/(vb+mx.scale)
        except Exception: icc=np.nan
        row(SD_,'S1',f'{s} peak: single-ball ICC(1)',icc,len(t),'mixed model, workshop fixed effect, bowler random intercept, as block 4')
        pace(SD_,f'{s} peak (bowler mean)',bt['pk'+s],10+j)
    sub=bt.ws.isin(['BLR001','LDH001']).values; bs_=bt[sub]; ws_=pd.factorize(bs_.ws)[0]; T2='S1 BLR001 + LDH001 only'
    for j,s in enumerate('HBSA'):
        xx=bs_['pk'+s].values; r,p=srho(xx,bs_.sp.values,ws_); lo,hi,nn=brho(xx,bs_.sp.values,ws_,20+j)
        row(SD_,T2,f'{s} peak (bowler mean): Spearman rho (workshop-centred)',r,len(bs_),'not in the BH family'); row(SD_,T2,f'{s} peak: Spearman p',p,len(bs_),''); row(SD_,T2,f'{s} peak: bootstrap 95% CI low',lo,len(bs_),''); row(SD_,T2,f'{s} peak: bootstrap 95% CI high',hi,len(bs_),'')
    q=multipletests([f_[2] for f_ in fam],method='fdr_bh')[1]
    for (sec,name,p),qq in zip(fam,q): row(sec,BL,name+': BH q (family of Spearman p values)',qq,len(bt),'')
    row(SD_,BL,'number of tests in the BH family',len(fam),len(bt),'4 order-against-pace Spearman tests (c) plus 4 peak-size Spearman tests (d); OLS p values and the two-workshop version are not in the family')
    # ---------- (e) ----------
    SE='e matched vs unmatched'
    wsl=sorted(S1.ws.unique())
    for wsn in wsl+['pooled']:
        a=S1 if wsn=='pooled' else S1[S1.wsx==wsn]; b=S3 if wsn=='pooled' else S3[S3.wsx==wsn]
        for st,df in [('S1 (matched) '+wsn,a),('S3 (unmatched) '+wsn,b)]:
            row(SE,st,'n balls',len(df),len(df)); row(SE,st,'n capture sessions',df.session_id.nunique(),len(df))
            for m in FL: row(SE,st,'share '+m,df[m].mean() if len(df) else np.nan,len(df))
            row(SE,st,'distinct orders seen (of 24)',df.ord17.nunique(),len(df))
            row(SE,st,'median balls per capture session (within the set)',float(df.groupby('session_id').size().median()),len(df))
            row(SE,st,'median arm peak speed (deg/s)',float(df.pkA.median()),len(df))
    U=pd.concat([S1.assign(t=0)[['session_id','wsx','t','arm_before_hip']],S3.assign(t=1)[['session_id','wsx','t','arm_before_hip']]])
    U=U.groupby(['session_id','t']).agg(ws=('wsx','first'),a=('arm_before_hip','sum'),n=('arm_before_hip','size')).reset_index()
    uw=pd.factorize(U.ws,sort=True)[0]; nw=uw.max()+1; ua=U.a.values; un=U.n.values.astype(float); ut=U.t.values.copy()
    def diffs(t):
        k=uw*2+t; sa=np.bincount(k,weights=ua,minlength=nw*2).reshape(nw,2); sn=np.bincount(k,weights=un,minlength=nw*2).reshape(nw,2)
        with np.errstate(all='ignore'): per=sa[:,0]/sn[:,0]-sa[:,1]/sn[:,1]
        pool=sa[:,0].sum()/sn[:,0].sum()-sa[:,1].sum()/sn[:,1].sum(); return np.append(per,pool)
    obs=diffs(ut); rng=np.random.default_rng(1730); B=2000; sim=np.empty((B,nw+1)); gix=[np.where(uw==g)[0] for g in range(nw)]
    for b_ in range(B):
        t=ut.copy()
        for ix in gix: t[ix]=rng.permutation(ut[ix])
        sim[b_]=diffs(t)
    labs=list(pd.factorize(U.ws,sort=True)[1])+['pooled']
    for j,l in enumerate(labs):
        nunits=int((uw==j).sum()) if j<nw else len(U)
        row(SE,'test '+l,'difference in arm-before-hip share, matched minus unmatched',obs[j],nunits,'units are capture session by ball type; type labels shuffled across units within workshop, 2000 shuffles')
        row(SE,'test '+l,'permutation p (two-sided, share of shuffles with |diff| at or above observed)',float((np.abs(sim[:,j])>=abs(obs[j])-1e-12).mean()) if not np.isnan(obs[j]) else np.nan,nunits,'')
    s1ids=set(S1.person_D); shared_any=0; shared_other=0; only3=0; only3_sh=0; s1uu=set(S1.session_id); tot3=S3.session_id.nunique()
    for u,z in S3.groupby('session_id'):
        ids=set(z.person_D); shared_any+=bool(ids&s1ids); oth=bool(ids&set(S1[S1.session_id!=u].person_D)); shared_other+=oth
        if u not in s1uu: only3+=1; only3_sh+=oth
    UN='S3 unmatched captures'
    row(SE,UN,'scheme D IDs exist for unmatched rows','yes',len(S3),'every workshop row carries person_53, person_43 and the ambiguous-name flag')
    row(SE,UN,'unmatched capture sessions',tot3,len(S3),''); row(SE,UN,'unmatched bowlers (scheme D)',S3.person_D.nunique(),len(S3),'')
    row(SE,UN,'captures sharing a bowler ID with any matched (S1) ball',shared_any,len(S3),'includes captures that also hold matched balls')
    row(SE,UN,'captures sharing a bowler ID with a matched ball in a different capture',shared_other,len(S3),'')
    row(SE,UN,'captures with no S1 ball at all',only3,len(S3),'')
    row(SE,UN,'of those, captures sharing a bowler ID with a matched ball in another capture',only3_sh,len(S3),'')
    row(SE,UN,'unmatched bowlers also present in S1',len(set(S3.person_D)&s1ids),len(S3),'')
    # ---------- (f) added 26 Nov 2026: pairings used in the sequence check figure ----------
    SF='f pairings'
    _o=S1.ord17.astype(str)
    PAIR={'hip before arm':(_o.str.find('H')<_o.str.find('A')).astype(float),'back before arm':(_o.str.find('B')<_o.str.find('A')).astype(float),'hip before back':(_o.str.find('H')<_o.str.find('B')).astype(float)}
    _cols=[k.replace(' ','_') for k in PAIR]
    _S=S1.assign(**{k.replace(' ','_'):v for k,v in PAIR.items()})
    _g=_S.groupby('session_id')
    _cnt=_g[_cols].sum().values; _nn=_g.size().values; _k=len(_nn)
    _ix=np.random.default_rng(1701).integers(0,_k,(2000,_k)); _s=_cnt[_ix].sum(1)/_nn[_ix].sum(1)[:,None]; _lo,_hi=np.percentile(_s,[2.5,97.5],axis=0)
    for j,(k,v) in enumerate(PAIR.items()):
        row(SF,'S1','share '+k,v.mean(),len(S1),'280 balls, 44 bowlers, 55 capture sessions')
        row(SF,'S1','share '+k+' 95% CI low (cluster bootstrap over capture sessions, 2000 draws)',_lo[j],len(S1),'seed 1701, same session draws as block (a) S1')
        row(SF,'S1','share '+k+' 95% CI high',_hi[j],len(S1),'seed 1701, same session draws as block (a) S1')
    _pbt=_S.groupby('person_D').agg(n=('session_id','size'),**{c:(c,'mean') for c in _cols}).reset_index(drop=True)
    _pbt=_pbt[_pbt.n>=4].reset_index(drop=True)
    _pbt.insert(0,'row',range(1,len(_pbt)+1))
    _pbt.rename(columns={'n':'n_balls','hip_before_arm':'share_hip_before_arm','back_before_arm':'share_back_before_arm','hip_before_back':'share_hip_before_back'})[['row','n_balls','share_hip_before_arm','share_back_before_arm','share_hip_before_back']].to_csv(OUT+'/17b_Sequence_per_bowler.csv',index=False)
    PBF='S1 per bowler (scheme D, 4+ balls)'
    for k,c in zip(PAIR,_cols):
        x_=_pbt[c].values; nb_=len(x_)
        row(SF,PBF,k+': number of bowlers',nb_,len(gb),'')
        row(SF,PBF,k+': median share of balls',float(np.median(x_)),len(gb),'')
        row(SF,PBF,k+': bowlers in the expected order on every ball (share = 1)',int((x_>=1-1e-12).sum()),len(gb),'')
        row(SF,PBF,k+': bowlers in the expected order on at least 75% of balls',int((x_>=0.75-1e-12).sum()),len(gb),'')
        row(SF,PBF,k+': bowlers in the expected order on fewer than half of balls',int((x_<0.5-1e-12).sum()),len(gb),'')
        row(SF,PBF,k+': bowlers in the expected order on no ball',int((x_<=1e-12).sum()),len(gb),'')
    # ---------- (g) added 26 Nov 2026: bowlers grouped by share of balls with hip before arm ----------
    SG='g groups by hip-before-arm'
    _bg=_S.groupby('person_D').agg(ws=('ws','first'),n=('session_id','size'),sp=('sp','mean'),jump=('jump','mean'),pkA=('pkA','mean'),hba=('hip_before_arm','mean'),bba=('back_before_arm','mean')).reset_index(drop=True)
    _bg=_bg[_bg.n>=4].reset_index(drop=True); _nb=len(_bg)
    _wg=pd.factorize(_bg.ws,sort=True)[0]
    _bg['sp_c']=cen_(_bg.sp.values,_wg); _bg['jump_c']=cen_(_bg.jump.values,_wg)
    _bg['sp_res']=smf.ols('sp~jump+C(ws)',_bg).fit().resid.values
    _grp=np.where(_bg.hba>=1-1e-12,'every ball',np.where(_bg.hba>=0.5-1e-12,'half or more, not all','fewer than half'))
    GCMP='comparison and chance check'
    for gl in ['every ball','half or more, not all','fewer than half']:
        z=_bg[_grp==gl]
        row(SG,gl,'number of bowlers',len(z),_nb,'share of balls with hip before arm: every ball = 1; half or more but not all = at least 0.5 and below 1; fewer than half = below 0.5')
        for w_ in sorted(_bg.ws.unique()): row(SG,gl,'bowlers in workshop '+w_,int((z.ws==w_).sum()),_nb,'')
        row(SG,gl,'mean balls per bowler',float(z.n.mean()),len(z),''); row(SG,gl,'median balls per bowler',float(z.n.median()),len(z),'')
        row(SG,gl,'mean ball speed, raw (km/h)',float(z.sp.mean()),len(z),'mean of bowler means'); row(SG,gl,'mean ball speed, workshop means removed (km/h)',float(z.sp_c.mean()),len(z),'bowler mean minus the mean of the bowler means in the same workshop, over the '+str(_nb)+' bowlers')
        row(SG,gl,'mean approach speed, raw (m/s)',float(z.jump.mean()),len(z),'Jump.StrideSpeed/100, mean of bowler means'); row(SG,gl,'mean approach speed, workshop-centred (m/s)',float(z.jump_c.mean()),len(z),'')
        row(SG,gl,'mean arm peak speed (deg/s)',float(z.pkA.mean()),len(z),'arm peak size from the kinematic sequence (peak A), mean of bowler means')
    _ga=_bg.hba.values>=1-1e-12; _gb=_bg.hba.values<0.5-1e-12
    def _gtest(col,lab,seed):
        a=_bg[col].values[_ga]; b=_bg[col].values[_gb]; obs=a.mean()-b.mean(); allv=np.concatenate([a,b]); na=len(a)
        rng=np.random.default_rng(seed); B=10000; ps=np.empty(B)
        for i in range(B):
            q=rng.permutation(len(allv)); ps[i]=allv[q[:na]].mean()-allv[q[na:]].mean()
        pv=float((np.abs(ps)>=abs(obs)-1e-12).mean())
        rb=np.random.default_rng(seed+1); bs=np.empty(B)
        for i in range(B): bs[i]=rb.choice(a,len(a)).mean()-rb.choice(b,len(b)).mean()
        lo,hi=np.percentile(bs,[2.5,97.5])
        nt=f'{len(a)} bowlers with every ball against {len(b)} with fewer than half'
        row(SG,GCMP,lab+': difference, every ball minus fewer than half (km/h)',float(obs),len(allv),nt)
        row(SG,GCMP,lab+': permutation p (two-sided, 10000 shuffles of group labels, seed %d)'%seed,pv,len(allv),'share of shuffles with |difference| at or above observed')
        row(SG,GCMP,lab+': bootstrap 95% CI low (resample bowlers within group, 10000 draws, seed '+str(seed+1)+')',float(lo),len(allv),''); row(SG,GCMP,lab+': bootstrap 95% CI high',float(hi),len(allv),'')
    _gtest('sp_c','ball speed, workshop-centred',1750)
    _gtest('sp_res','ball speed after removing approach speed and workshop',1752)
    _rr=_st.spearmanr(_bg.hba.values,_bg.sp_c.values)
    row(SG,GCMP,'share of balls hip before arm with workshop-centred ball speed: Spearman rho',float(_rr[0]),_nb,'all %d bowlers with 4+ balls; many tied shares'%_nb); row(SG,GCMP,'share of balls hip before arm with workshop-centred ball speed: Spearman p',float(_rr[1]),_nb,'')
    _nvec=_bg.n.values.astype(int)
    for pk_,col_,seed_ in [('hip before arm','hip_before_arm',1760),('back before arm','back_before_arm',1761)]:
        sh_=_bg['hba' if col_=='hip_before_arm' else 'bba'].values; pp_=float(_S[col_].mean())
        obs3=[int((sh_>=1-1e-12).sum()),int((sh_<0.5-1e-12).sum()),int((sh_<=1e-12).sum())]
        X=np.random.default_rng(seed_).binomial(_nvec[None,:],pp_,size=(10000,_nb))
        sims=[(X==_nvec[None,:]).sum(1),(2*X<_nvec[None,:]).sum(1),(X==0).sum(1)]
        row(SG,GCMP,pk_+': pooled S1 probability (all %d balls)'%len(_S),pp_,len(_S),'used for the chance check')
        for nm,ob,sm in zip(['every ball (share = 1)','fewer than half','no ball'],obs3,sims):
            row(SG,GCMP,pk_+', bowlers with it on '+nm+': observed',ob,_nb,'')
            row(SG,GCMP,pk_+', bowlers with it on '+nm+': expected by chance, mean of 10000 simulations (seed %d)'%seed_,float(sm.mean()),_nb,'each ball independently has the pair with the pooled S1 probability; each bowler keeps his actual number of balls')
            row(SG,GCMP,pk_+', bowlers with it on '+nm+': chance 2.5th percentile',float(np.percentile(sm,2.5)),_nb,''); row(SG,GCMP,pk_+', bowlers with it on '+nm+': chance 97.5th percentile',float(np.percentile(sm,97.5)),_nb,'')
            row(SG,GCMP,pk_+', bowlers with it on '+nm+': share of simulations with at least the observed count',float((sm>=ob).mean()),_nb,'')
    # ---------- (h) added 26 Nov 2026: consistency against pace ----------
    SH='h consistency against pace'; BLH='S1 bowler level (scheme D, 4+ balls)'
    _H=_S.copy(); _H['_ob']=_H.ord17.astype(str)
    _rowsH=[]
    for _pid,_z in _H.groupby('person_D'):
        if len(_z)<4: continue
        _n=len(_z); _e=float(_z.hip_before_arm.mean()); _vc=_z._ob.value_counts()
        def _cv(c): _m=_z[c].mean(); return float(_z[c].std(ddof=1)/_m) if _m==_m and _m!=0 else np.nan
        _rowsH.append(dict(ws=_z.ws.iloc[0],n=_n,sp=_z.sp.mean(),jump=_z.jump.mean(),E=_e,C1=max(_e,1-_e),C2=float(_vc.iloc[0]/_n),C3=float(len(_vc)/_n),
            V1=_cv('pkH'),V2=_cv('pkB'),V3=_cv('pkS'),V4=_cv('pkA'),Vj=float(_z.jump.std(ddof=1))))
    _bh=pd.DataFrame(_rowsH); _nh=len(_bh); _wh=pd.factorize(_bh.ws,sort=True)[0]
    _bh['sp_c']=cen_(_bh.sp.values,_wh); _bh['jump_c']=cen_(_bh.jump.values,_wh)
    _MEAS=[('E','E: share of balls hip before arm (expected order)'),('C1','C1: consistency of hip/arm pairing, max(E, 1 - E)'),('C2','C2: share of balls on the bowler\'s most common four-letter order'),('C3','C3: distinct four-letter orders divided by balls (lower = more consistent)'),
           ('V1','V1: within-bowler CV of hip peak speed'),('V2','V2: within-bowler CV of back peak speed'),('V3','V3: within-bowler CV of shoulder peak speed'),('V4','V4: within-bowler CV of arm peak speed'),('Vj','Vj: within-bowler SD of approach speed (m/s)')]
    def _rk(v): return _st.rankdata(np.asarray(v,float))
    def _partial(xc):
        t=_bh.assign(x=xc.values); t=t[['sp','x','n','ws']].dropna()
        Xc=pd.get_dummies(t.ws,drop_first=True).astype(float); Xc['rn']=_rk(t.n.values); Xc['c']=1.0
        def res(y): b=np.linalg.lstsq(Xc.values,y,rcond=None)[0]; return y-Xc.values@b
        ra,rb=res(_rk(t.sp.values)),res(_rk(t.x.values))
        if np.std(ra)<1e-12 or np.std(rb)<1e-12: return np.nan,np.nan
        r=np.corrcoef(ra,rb)[0,1]; df=len(t)-Xc.shape[1]-1; tt=r*np.sqrt(df/(1-r*r)); return float(r),float(2*_st.t.sf(abs(tt),df))
    def _bootH(x,y,w,seed,B=5000):
        rng=np.random.default_rng(seed); n=len(x); o=np.empty(B)
        for i in range(B):
            ix=rng.integers(0,n,n); o[i]=_st.spearmanr(cen_(x[ix],w[ix]),cen_(y[ix],w[ix]))[0]
        return np.nanpercentile(o,2.5),np.nanpercentile(o,97.5),int(np.isnan(o).sum())
    _famH=[]
    for _j,(_k,_lab) in enumerate(_MEAS):
        _x=_bh[_k]; _r,_pp=srho(_x.values,_bh.sp.values,_wh); _lo,_hi,_nn=_bootH(_x.values,_bh.sp.values,_wh,1780+_j)
        _pr,_ppp=_partial(_x)
        try: _po=smf.ols('sp~jump+x+n+C(ws)',_bh.assign(x=_x.values)).fit().pvalues['x']
        except Exception: _po=np.nan
        _nt=f'{len(_x)-_x.nunique()} tied bowler values'
        row(SH,BLH,_lab+': Spearman rho with ball speed (workshop-centred)',_r,_nh,_nt); row(SH,BLH,_lab+': Spearman p',_pp,_nh,'')
        row(SH,BLH,_lab+': bootstrap 95% CI low (resample bowlers, 5000, seed '+str(1780+_j)+')',_lo,_nh,f'{_nn} draws undefined' if _nn else ''); row(SH,BLH,_lab+': bootstrap 95% CI high',_hi,_nh,'')
        row(SH,BLH,_lab+': partial rank correlation with ball speed, n balls and workshop held fixed',_pr,_nh,'ranks residualised on workshop dummies and rank of number of balls'); row(SH,BLH,_lab+': partial Spearman p',_ppp,_nh,'')
        row(SH,BLH,_lab+': p beyond approach speed (OLS speed ~ jump + measure + workshop + n balls)',_po,_nh,'')
        _famH.append((_lab,_pp))
    _qH=multipletests([f_[1] for f_ in _famH],method='fdr_bh')[1]
    for (_lab,_pp),_qq in zip(_famH,_qH): row(SH,BLH,_lab+': BH q (family of Spearman p values)',_qq,_nh,'')
    row(SH,BLH,'number of tests in the BH family',len(_famH),_nh,'nine Spearman tests in this block (h)')
    _gH={'always in expected order (C1 = 1, E = 1)':(_bh.C1>=1-1e-12)&(_bh.E>=1-1e-12),'never in expected order (C1 = 1, E = 0)':(_bh.C1>=1-1e-12)&(_bh.E<=1e-12),'mixed (C1 < 1)':(_bh.C1<1-1e-12)}
    for _gl,_mk in _gH.items():
        _z=_bh[_mk.values]
        row(SH,_gl,'number of bowlers',len(_z),_nh,'bowlers with 4+ balls, S1 scheme D'); row(SH,_gl,'mean ball speed, raw (km/h)',float(_z.sp.mean()) if len(_z) else np.nan,len(_z),'mean of bowler means')
        row(SH,_gl,'mean ball speed, workshop means removed (km/h)',float(_z.sp_c.mean()) if len(_z) else np.nan,len(_z),'centred over all %d bowlers'%_nh); row(SH,_gl,'mean approach speed, raw (m/s)',float(_z.jump.mean()) if len(_z) else np.nan,len(_z),'Jump.StrideSpeed/100, mean of bowler means')
    _pO=(_H.groupby('_ob').size()/len(_H)).reindex(ALLORD).fillna(0).values; _pO=_pO/_pO.sum()
    _hmask=np.array([o_.find('H')<o_.find('A') for o_ in ALLORD])
    _nvH=_bh.n.values.astype(int); _rg=np.random.default_rng(1770); _c1s=np.zeros((10000,_nh)); _c2s=np.zeros((10000,_nh))
    for _i,_nb_ in enumerate(_nvH):
        _M=_rg.multinomial(_nb_,_pO,size=10000); _e=_M[:,_hmask].sum(1)/_nb_
        _c1s[:,_i]=np.maximum(_e,1-_e); _c2s[:,_i]=_M.max(1)/_nb_
    for _nm,_sm,_ob in [('C1',_c1s.mean(1),float(_bh.C1.mean())),('C2',_c2s.mean(1),float(_bh.C2.mean()))]:
        row(SH,GCMP,'chance check, mean '+_nm+' across bowlers: observed',_ob,_nh,'each ball independently drawn from the pooled S1 order frequencies (all %d balls), each bowler keeps his number of balls, 10000 simulations, seed 1770'%len(_H))
        row(SH,GCMP,'chance check, mean '+_nm+' across bowlers: mean of simulations',float(_sm.mean()),_nh,''); row(SH,GCMP,'chance check, mean '+_nm+': simulated 2.5th percentile',float(np.percentile(_sm,2.5)),_nh,''); row(SH,GCMP,'chance check, mean '+_nm+': simulated 97.5th percentile',float(np.percentile(_sm,97.5)),_nh,'')
        row(SH,GCMP,'chance check, mean '+_nm+': share of simulations at least as high as observed',float((_sm>=_ob-1e-12).mean()),_nh,'')
    # ---------- (i) added 26 Nov 2026: sequence groups against pace ----------
    SI='i sequence groups against pace'; SIS='S1 scheme D, bowlers with 4+ balls'
    _HI=_S.sort_values(['session_id','idx'],kind='mergesort').copy()
    _bi=_HI.groupby('person_D').agg(ws=('ws','first'),n=('session_id','size'),sp=('sp','mean'),jump=('jump','mean'),E=('hip_before_arm','mean')).reset_index()
    _first4=_HI.groupby('person_D').head(4).groupby('person_D').hip_before_arm.mean().rename('E4').reset_index()
    _bi=_bi.merge(_first4,on='person_D'); _bi=_bi[_bi.n>=4].reset_index(drop=True); _ni=len(_bi)
    _wi=pd.factorize(_bi.ws,sort=True)[0]
    _bi['sp_c']=cen_(_bi.sp.values,_wi); _bi['jump_c']=cen_(_bi.jump.values,_wi)
    _bi['sp_res']=smf.ols('sp~jump+C(ws)',_bi).fit().resid.values
    def _cls(e): return np.where(e>=1-1e-12,'CE',np.where(e<=1e-12,'CU','MX'))
    _bi['g']=_cls(_bi.E.values); _bi['g4']=_cls(_bi.E4.values)
    GL=['CE','CU','MX']; GN={'CE':'CE (consistent, expected, E = 1)','CU':'CU (consistent, not expected, E = 0)','MX':'MX (order changes, 0 < E < 1)'}
    for g_ in GL: row(SI,SIS,'number of bowlers, '+GN[g_],int((_bi.g==g_).sum()),_ni,'expected 13, 3 and 24' if g_=='CE' else '')
    row(SI,SIS,'number of bowlers, consistent (CE + CU)',int((_bi.g!='MX').sum()),_ni,'expected 16')
    row(SI,SIS,'number of balls, all 40 bowlers',int(_bi.n.sum()),_ni,'')
    def _two(x,y,seed,B=5000,P=10000):
        obs=x.mean()-y.mean(); al=np.concatenate([x,y]); na=len(x); rng=np.random.default_rng(seed)
        q=np.argsort(rng.random((P,len(al))),axis=1); sh=al[q]; ps=sh[:,:na].mean(1)-sh[:,na:].mean(1)
        pv=float((np.abs(ps)>=abs(obs)-1e-12).mean())
        rb=np.random.default_rng(seed+1); bs=rb.choice(x,(B,len(x))).mean(1)-rb.choice(y,(B,len(y))).mean(1)
        lo,hi=np.percentile(bs,[2.5,97.5]); return float(obs),float(lo),float(hi),pv
    _V={'CE':_bi.g=='CE','CU':_bi.g=='CU','MX':_bi.g=='MX'}; _V['CON']=_bi.g!='MX'
    def _rep(tag,A,Bk,seed):
        a=_bi[_V[A].values]; b=_bi[_V[Bk].values]; nt=f'{len(a)} bowlers against {len(b)}'
        for col,lab,off in [('sp_c','ball speed, workshop means removed',0),('sp_res','ball speed after removing approach speed and workshop',10)]:
            o,lo,hi,pv=_two(a[col].values,b[col].values,seed+off)
            row(SI,SIS,tag+': difference in '+lab+' (km/h)',o,len(a)+len(b),nt)
            row(SI,SIS,tag+': bootstrap 95% CI low, '+lab+' (resample bowlers within group, 5000 draws, seed %d)'%(seed+off+1),lo,len(a)+len(b),'')
            row(SI,SIS,tag+': bootstrap 95% CI high, '+lab,hi,len(a)+len(b),'')
            row(SI,SIS,tag+': permutation p, '+lab+' (two-sided, 10000 shuffles, seed %d)'%(seed+off),pv,len(a)+len(b),'')
        for nm,z in [(A,a),(Bk,b)]:
            row(SI,SIS,tag+': '+nm+' mean ball speed, raw (km/h)',float(z.sp.mean()),len(z),'mean of bowler means')
            row(SI,SIS,tag+': '+nm+' SD of bowler mean ball speed, raw (km/h)',float(z.sp.std(ddof=1)),len(z),'sample SD of bowler means')
            row(SI,SIS,tag+': '+nm+' mean approach speed (m/s)',float(z.jump.mean()),len(z),'Jump.StrideSpeed/100, mean of bowler means')
    _rep('(a) consistent (CE + CU) against MX','CON','MX',1800)
    _rep('(b) CE against MX','CE','MX',1820)
    # CE against CU: difference and permutation p only
    _a=_bi[_V['CE'].values]; _b=_bi[_V['CU'].values]
    o,lo,hi,pv=_two(_a.sp_c.values,_b.sp_c.values,1840)
    row(SI,SIS,'(b) CE against CU: difference in ball speed, workshop means removed (km/h)',o,len(_a)+len(_b),'CU has 3 bowlers: very small, descriptive only')
    row(SI,SIS,'(b) CE against CU: permutation p, ball speed workshop means removed (two-sided, 10000 shuffles, seed 1840)',pv,len(_a)+len(_b),'CU has 3 bowlers: very small, descriptive only')
    for nm,z in [('CE',_a),('CU',_b)]:
        row(SI,SIS,'(b) CE against CU: '+nm+' mean ball speed, raw (km/h)',float(z.sp.mean()),len(z),'CU has 3 bowlers')
        row(SI,SIS,'(b) CE against CU: '+nm+' mean ball speed, workshop means removed (km/h)',float(z.sp_c.mean()),len(z),'CU has 3 bowlers')
    # (c) where the fastest bowlers sit
    from scipy.stats import hypergeom as _hg
    nCE=int((_bi.g=='CE').sum()); NN=_ni; q_=NN//4
    for rk,lab in [('sp_c','ranked by ball speed with workshop means removed'),('sp','ranked by raw ball speed')]:
        o_=np.argsort(-_bi[rk].values,kind='mergesort'); top=_bi.g.values[o_[:10]]; bot=_bi.g.values[o_[-10:]]
        for nm,gg in [('top 10',top),('bottom 10',bot)]:
            for g_ in GL: row(SI,SIS,f'(c) {lab}, {nm}: number of {g_} bowlers',int((gg==g_).sum()),10,'top quarter and bottom quarter are the same 10 bowlers as top 10 and bottom 10 (40 / 4 = 10)' if g_=='CE' else '')
        for g_ in GL: row(SI,SIS,f'(c) expected number of {g_} bowlers in a random 10 of 40',float((_bi.g==g_).sum()/NN*10),10,'')
        ot=int((top=='CE').sum()); ob=int((bot=='CE').sum())
        row(SI,SIS,f'(c) {lab}: hypergeometric p, at least {ot} CE bowlers in the top 10',float(_hg.sf(ot-1,NN,nCE,10)),10,'one-sided; 40 bowlers, %d CE'%nCE)
        row(SI,SIS,f'(c) {lab}: hypergeometric p, at most {ob} CE bowlers in the bottom 10',float(_hg.cdf(ob,NN,nCE,10)),10,'one-sided; 40 bowlers, %d CE'%nCE)
    # (d) ball level
    _bm=_bi[['person_D','g']]; _Z=_HI.merge(_bm,on='person_D'); _Z=_Z.sort_values(['session_id','idx'],kind='mergesort').reset_index(drop=True)
    _Z['sp_rel']=_Z.sp-_Z.groupby('ws').sp.transform('mean'); NB=len(_Z)
    for g_ in GL: row(SI,SIS,f'(d) share of all balls bowled by {g_}',float((_Z.g==g_).mean()),NB,'')
    row(SI,SIS,'(d) share of all balls with hip before arm',float(_Z.hip_before_arm.mean()),NB,'')
    for rk,lab in [('sp','raw ball speed'),('sp_rel','speed relative to the workshop mean')]:
        o_=np.argsort(-_Z[rk].values,kind='mergesort')
        for fr in [0.10,0.25]:
            k=int(round(fr*NB)); t=_Z.iloc[o_[:k]]
            for g_ in GL: row(SI,SIS,f'(d) fastest {int(fr*100)}% of balls by {lab}: share bowled by {g_}',float((t.g==g_).mean()),k,f'{k} balls')
            row(SI,SIS,f'(d) fastest {int(fr*100)}% of balls by {lab}: share with hip before arm',float(t.hip_before_arm.mean()),k,f'{k} balls')
    # (e) balls needed
    for g_ in GL: row(SI,SIS,'(e) first 4 balls only: number of bowlers, '+GN[g_],int((_bi.g4==g_).sum()),_ni,'')
    row(SI,SIS,'(e) bowlers classified the same with first 4 balls and all balls',int((_bi.g==_bi.g4).sum()),_ni,'of %d'%_ni)
    for a_ in GL:
        for b_ in GL: row(SI,SIS,f'(e) all-ball {a_} classified {b_} on first 4 balls',int(((_bi.g==a_)&(_bi.g4==b_)).sum()),_ni,'')
    # (f) per-bowler file
    _pf=_bi.sort_values('sp',ascending=False,kind='mergesort').reset_index(drop=True)
    _pf.insert(0,'row',range(1,len(_pf)+1))
    _pf.rename(columns={'g':'group','n':'n_balls','sp':'mean_ball_speed_raw','sp_c':'mean_ball_speed_workshop_removed','jump':'mean_approach_speed','ws':'workshop'})[['row','group','n_balls','E','mean_ball_speed_raw','mean_ball_speed_workshop_removed','mean_approach_speed','workshop']].to_csv(OUT+'/17c_Sequence_groups_per_bowler.csv',index=False)
    # ---- section j (added 27 Nov 2026): expected share with the proximal segment first, from published group means. A calculation, not data.
    from scipy.stats import norm as _nm, t as _tt
    _NOTE="authors' estimate from published group means; no study counted individuals"
    SJ='j expected shares, authors\' estimates'
    _nj=lambda v:'' if pd.isna(v) else str(int(v))
    _pj=lambda v:('>99.9' if v>=99.95 else ('<0.1' if v<0.05 else format(v,'.1f')))
    def _pp(mu_p,sd_p,mu_d,sd_d): return float(_nm.cdf((mu_d-mu_p)/np.sqrt(sd_p**2+sd_d**2))*100)
    _F=[('pelvis',26.0,2.5),('thorax',39.2,1.5),('upper arm',90.8,2.49)]
    _n=34; _tq=float(_tt.ppf(0.975,_n-1))
    for rd,fn,nn in [('printed spread read as SD',lambda v:v,''),('printed spread read as SE with n = 34 (SD = value x sqrt(34))',lambda v:v*np.sqrt(_n),_n),(f'printed spread read as 95% half-width with n = 34 (SD = value x sqrt(34) / t, t = {_tq:.3f} for 33 df)',lambda v:v*np.sqrt(_n)/_tq,_n)]:
        for (a,ma,sa),(b,mb,sb) in [(_F[0],_F[1]),(_F[1],_F[2]),(_F[0],_F[2])]:
            row(SJ,'Ferdinands, Kersting and Marshall 2013, rotational kinetic energy (% of front-foot contact to release); '+rd,f'{a} {ma} (printed spread {sa}) against {b} {mb} (printed spread {sb}); SD used {fn(sa):.2f} and {fn(sb):.2f}: expected share of bowlers with {a} peaking first (%)',round(_pp(ma,fn(sa),mb,fn(sb)),4),nn if nn!='' else None,_NOTE)
    for lab,(a,ma,sa),(b,mb,sb) in [('Middleton 2011 thesis Table 5.4, amateurs, timing of peak rotation speed (% of back-foot impact to release)',('pelvis',69.5,8.3),('thorax',74.8,5.8)),
            ('Middleton 2011 thesis Table 5.4, amateurs, timing of peak joint speed',('hip',50.4,10.2),('wrist',98.5,2.2)),
            ('Middleton 2011 thesis Table 5.4, amateurs, timing of peak joint speed',('hip',50.4,10.2),('elbow',89.5,3.7))]:
        row(SJ,lab+'; SD as printed',f'{a} {ma} (SD {sa}) against {b} {mb} (SD {sb}): expected share of bowlers with {a} peaking first (%)',round(_pp(ma,sa,mb,sb),4),None,_NOTE)
    R17=pd.DataFrame(rows); R17['n']=R17['n'].astype('Int64'); R17.to_csv(OUT+'/17_Sequence.csv',index=False)
    def fmt(v):
        if isinstance(v,(bool,np.bool_)): return str(v)
        if isinstance(v,(float,np.floating)): return '' if np.isnan(v) else f'{v:.3g}'
        return str(v)
    M=['## 17 Sequence output','','Kinematic sequence order (letters H hip, B back, S shoulder, A arm; the first letter is the segment the suit reports as peaking first) and the four peak sizes. Sets: S1 main analysis set (scheme D); S2 all workshop balls with a sequence order, approach-speed and tier 1 flight-time rules applied, no speed filter; S3 unmatched part of S2 (no app speed); S4 trial groups, each separately and descriptive only. Fixed seeds, 2000 draws throughout. Full long-format rows, with n and notes, are in 17_Sequence.csv.','']
    titles={'sets':'Ball sets and rule counts','a order':'(a) Order description','b repeatability':'(b) Repeatability of the order','c order vs pace':'(c) Order against pace','d peaks':'(d) Peak sizes','e matched vs unmatched':'(e) Matched against unmatched balls','f pairings':'(f) Pairings: hip, back and arm','g groups by hip-before-arm':'(g) Groups by hip-before-arm','h consistency against pace':'(h) Consistency against pace','i sequence groups against pace':'(i) Sequence groups against pace','j expected shares, authors\' estimates':'(j) Expected shares, authors\' estimates'}
    for sec,tt in titles.items():
        z=R17[R17.section==sec]; M+=['### '+tt,'']
        sets=list(dict.fromkeys(z.set)); mets=list(dict.fromkeys(z.metric))
        if sec.startswith('j '):
            M+=['| Source and reading | Calculation, inputs and result | Probability (%) | n | Note |','|---|---|---|---|---|']+[f'| {r.set} | {r.metric} | {_pj(r.value)} | {_nj(r.n)} | {r.note} |' for r in z.itertuples()]
        elif sec=='sets' or len(sets)==1:
            M+=['| Set | Metric | Value | n |','|---|---|---|---|']+[f'| {r.set} | {r.metric} | {fmt(r.value)} | {fmt(r.n)} |' for r in z.itertuples()]
        else:
            M+=['| Metric | '+' | '.join(sets)+' |','|---|'+'---|'*len(sets)]
            for m_ in mets:
                zz=z[z.metric==m_].drop_duplicates('set').set_index('set').value; M.append('| '+m_+' | '+' | '.join(fmt(zz[s]) if s in zz.index else '' for s in sets)+' |')
        M+=['']
        if sec=='a order': M+=['S4 groups are descriptive only, very small. Reported level: G2 has the highest level of bowlers; G1 is club to semi-professional level; both above the workshop bowlers. S1 and S2 intervals are cluster bootstrap over capture sessions. The chi-square tests the 24 orders against equal frequencies.','']
        if sec=='b repeatability': M+=['Agreement is the share of same-session (or same-bowler) ball pairs with the same value. Shuffles permute values across balls within the same workshop. p is the share of 2000 shuffles at or above the observed value.','']
        if sec=='c order vs pace': M+=['Spearman rho is workshop-centred at bowler level; p beyond approach speed is from OLS speed ~ jump + measure + workshop. q values are Benjamini-Hochberg over the family stated in block (d).','']
        if sec=='d peaks': M+=['Peak sizes are in the suit\'s units (deg/s). The BH family is the 4 order-against-pace Spearman p values in (c) plus the 4 peak-size Spearman p values here, 8 tests.','']
        if sec=='g groups by hip-before-arm': M+=['Bowlers with 4 or more balls in S1 (scheme D). Workshop-centred values subtract the workshop mean of the bowler means. The residual is from the bowler-level OLS speed ~ approach speed + workshop. Group difference tests compare every ball against fewer than half; permutation p is two-sided over 10000 label shuffles and the bootstrap resamples bowlers within group (10000 draws). The chance check simulates each ball independently with the pooled S1 probability, keeping each bowler\'s number of balls, 10000 simulations with a fixed seed.','']
        if sec=='h consistency against pace': M+=['Bowlers with 4 or more balls in S1 (scheme D). E is the share of balls with hip before arm; C1 = max(E, 1 - E); C2 is the share of balls on the bowler\'s most common four-letter order; C3 is distinct orders divided by balls. V1 to V4 are the within-bowler coefficient of variation (sample SD / mean) of the hip, back, shoulder and arm peak speeds; Vj is the within-bowler sample SD of approach speed. Spearman rho is on workshop-centred bowler means with a 5000-draw bowler bootstrap; the partial rank correlation holds workshop and rank of number of balls fixed; the OLS adds approach speed, workshop and number of balls. q values are Benjamini-Hochberg over the nine Spearman tests. Chance check: 10000 simulations of independent balls from the pooled S1 order frequencies.','']
        if sec=='i sequence groups against pace': M+=['Bowlers with 4 or more balls in S1 (scheme D), grouped by E, the share of balls with hip before arm: CE E = 1, CU E = 0, MX 0 < E < 1. Workshop-centred values subtract the workshop mean of the bowler means; the residual is from the bowler-level OLS speed ~ approach speed + workshop. Bootstrap resamples bowlers within group (5000 draws); permutation shuffles group labels (10000 shuffles); hypergeometric p is one-sided. Ball order is by capture session then ball index. CU has 3 bowlers, so comparisons with CU are descriptive.','']
        if sec.startswith('j '): M+=['This section is a calculation on published group means, not data from our suit. For each pair, the timing of each segment\'s peak is taken as normal and independent between segments; the expected share of bowlers with the proximal segment peaking first is the normal probability that its peak time is earlier than the distal segment\'s, using the difference of the means over the square root of the sum of the two variances. Ferdinands et al. print one spread value per segment without saying which kind, so it is read three ways (as SD; as SE with n = 34, so SD = value x sqrt(34); as a 95% half-width with n = 34, so SD = value x sqrt(34) divided by the 0.975 t quantile on 33 df). Middleton (2011) prints SDs. None of these studies counted individual bowlers; the percentages are what the published group means imply under the stated assumptions.','']
        if sec=='e matched vs unmatched': M+=['Permutation test: units are capture session by ball type; type labels are shuffled across units within workshop; the statistic is matched minus unmatched arm-before-hip share (ball-weighted); p is two-sided over 2000 shuffles.','']
    print('BLOCK17 rows',len(R17),'S1',len(S1),'S2',len(S2),'S3',len(S3),'check',chk)
    return M
B17_MD=block17()
# ================= BLOCKS 19 to 22 (added 26 Nov 2026) =================
import zlib
from scipy.stats import rankdata as _rankdata
def _bseed(lbl): return 1900000+zlib.crc32(lbl.encode())%1000000
def _cen_a(v,w):
    cnt=np.bincount(w); mu=np.bincount(w,weights=v)/np.where(cnt==0,1,cnt); return v-mu[w]
def _boot_corr(x,y,w,B=5000,seed=0):
    n=len(x); rng=np.random.default_rng(seed); ix=rng.integers(0,n,(B,n)); X=x[ix]; Y=y[ix]; Wd=w[ix]
    def cen(V):
        out=V.copy()
        for g in np.unique(w):
            m=(Wd==g); c=m.sum(1); s_=(V*m).sum(1); mu=np.divide(s_,c,out=np.zeros(B),where=c>0); out=out-np.where(m,mu[:,None],0.0)
        return out
    def rc(A,Bm):
        A=A-A.mean(1,keepdims=True); Bm=Bm-Bm.mean(1,keepdims=True); den=np.sqrt((A*A).sum(1)*(Bm*Bm).sum(1))
        return np.divide((A*Bm).sum(1),den,out=np.full(B,np.nan),where=den>0)
    Xc,Yc=cen(X),cen(Y)
    res={'Pearson uncentred':rc(X,Y),'Pearson centred':rc(Xc,Yc),'Spearman uncentred':rc(_rankdata(X,axis=1),_rankdata(Y,axis=1)),'Spearman centred':rc(_rankdata(Xc,axis=1),_rankdata(Yc,axis=1))}
    return {k:(float(np.nanpercentile(v,2.5)),float(np.nanpercentile(v,97.5))) for k,v in res.items()}
PC={}   # p-value counter, filled by blocks 19 (here) and by the tabulation in block 22
def _pc(block,cat,k=1): PC[(block,cat)]=PC.get((block,cat),0)+k
BAND_NOTE='band is defined on the outcome (bowler mean speed 90 to 115 km/h), so the sample is selected on the dependent variable and its range is cut'
B19=[]
def _cell(section,measure,scheme,subset,x,y,w,note='',single=False):
    x=np.asarray(x,float); y=np.asarray(y,float); w=pd.factorize(np.asarray(w))[0]; n=len(x)
    if n<5:
        for meth in (['Spearman','Pearson'] if single else ['Spearman centred','Spearman uncentred','Pearson centred','Pearson uncentred']):
            B19.append(dict(section=section,measure=measure,scheme=scheme,subset=subset,method=meth,estimate=np.nan,ci_lo=np.nan,ci_hi=np.nan,p=np.nan,n=n,note=(note+'; ' if note else '')+'fewer than 5 bowlers'))
        return
    bc=_boot_corr(x,y,w,5000,_bseed(f'{section}|{measure}|{scheme}|{subset}'))
    xc,yc=_cen_a(x,w),_cen_a(y,w)
    est={'Spearman centred':stats.spearmanr(xc,yc),'Spearman uncentred':stats.spearmanr(x,y),'Pearson centred':stats.pearsonr(xc,yc),'Pearson uncentred':stats.pearsonr(x,y)}
    for meth,res_ in est.items():
        if single and 'centred' in meth and not meth.endswith('uncentred'): continue
        lab=meth.replace(' uncentred','') if single else meth
        lo,hi=bc[meth]; B19.append(dict(section=section,measure=measure,scheme=scheme,subset=subset,method=lab,estimate=float(res_[0]),ci_lo=lo,ci_hi=hi,p=float(res_[1]),n=n,note=note)); _pc('19 Approach speed, both measures','sensitivity variants')
MEAS=[('jump stride speed (Jump.StrideSpeed/100)','jump'),('peak run-up speed (General.MaxRunUpSpeed/100)','runup')]
BT={}
for s_,(dd_,col_) in SCH.items():
    b_=btab(dd_,col_); BT[s_]=b_.dropna(subset=['sp','jump','runup']).copy()
S19='1 headline, all bowlers, by scheme'
for s_ in ['D','A','B','C']:
    b_=BT[s_]
    for ml,mc in MEAS: _cell(S19,ml,s_,'all bowlers',b_[mc],b_.sp,b_.ws,'bowler level; centred = workshop means removed; bootstrap resamples bowlers, 5000 draws, seeded')
bD=BT['D']
S19w='2 within each workshop (scheme D)'
for ws_ in sorted(bD.ws.unique()):
    z=bD[bD.ws==ws_]
    for ml,mc in MEAS: _cell(S19w,ml,'D','workshop '+ws_,z[mc],z.sp,z.ws,'single workshop, so centring changes nothing',single=True)
S19l='3 leave one workshop out (scheme D)'
for ws_ in sorted(bD.ws.unique()):
    z=bD[bD.ws!=ws_]
    for ml,mc in MEAS: _cell(S19l,ml,'D','without workshop '+ws_,z[mc],z.sp,z.ws,'')
S19b='4 90 to 115 km/h band (scheme D)'
zb=bD[(bD.sp>=90)&(bD.sp<=115)]
for ml,mc in MEAS: _cell(S19b,ml,'D','band 90-115',zb[mc],zb.sp,zb.ws,BAND_NOTE)
S19o='5 bowler-level OLS slope (km/h per m/s)'
for s_ in ['D']:
    b_=BT[s_]
    for ml,mc in MEAS:
        for lab,fm in [('without workshop',f'sp~{mc}'),('with workshop',f'sp~{mc}+C(ws)')]:
            m_=smf.ols(fm,b_).fit(); ci_=m_.conf_int().loc[mc]
            B19.append(dict(section=S19o,measure=ml,scheme=s_,subset='all bowlers',method='OLS slope '+lab,estimate=float(m_.params[mc]),ci_lo=float(ci_[0]),ci_hi=float(ci_[1]),p=float(m_.pvalues[mc]),n=int(m_.nobs),note='slope in km/h per m/s, 95% confidence interval')); _pc('19 Approach speed, both measures','sensitivity variants')
R19=pd.DataFrame(B19); R19.to_csv(OUT+'/19_Approach_speed_both_measures.csv',index=False)
def _fp(v): return '' if v!=v else ('<0.001' if v<0.001 else f'{v:.3f}')
B19_MD=['## 19 Approach speed, both measures','','Bowler-level link between bowling speed and each of two approach-speed measures: jump stride speed (Jump.StrideSpeed/100, m/s) and peak run-up speed (General.MaxRunUpSpeed/100, m/s). Spearman and Pearson, each with workshop means removed ("centred") and without removing them ("uncentred"). Bootstrap 95% intervals resample bowlers (5000 draws, fixed seed per cell); the workshop means are recomputed within each resample. n is the number of bowlers. p values are from scipy on the point estimate. Full long-format rows are in 19_Approach_speed_both_measures.csv.','']
for sec in R19.section.unique():
    z=R19[R19.section==sec]; B19_MD+=['### '+sec,'']
    if sec.startswith('5'):
        B19_MD+=['| Measure | Scheme | Model | Slope (km/h per m/s) | 95% CI | p | n |','|---|---|---|---|---|---|---|']+[f'| {r.measure} | {r.scheme} | {r.method} | {r.estimate:.2f} | {r.ci_lo:.2f} to {r.ci_hi:.2f} | {_fp(r.p)} | {r.n} |' for r in z.itertuples()]
    else:
        B19_MD+=['| Measure | Scheme | Subset | Method | Estimate | 95% CI | p | n | Note |','|---|---|---|---|---|---|---|---|---|']+[f'| {r.measure.split(" (")[0]} | {r.scheme} | {r.subset} | {r.method} | {r.estimate:.2f} | {r.ci_lo:.2f} to {r.ci_hi:.2f} | {_fp(r.p)} | {r.n} | {r.note if (sec.startswith("4") or "fewer" in str(r.note)) else ""} |' for r in z.itertuples()]
    B19_MD.append('')

# ---- block 20: held-out prediction baselines ----
def _loo_np(y,X):
    n=len(y); pr=np.empty(n)
    for i in range(n):
        m=np.ones(n,bool); m[i]=False; bt_=np.linalg.lstsq(X[m],y[m],rcond=None)[0]; pr[i]=X[i]@bt_
    return pr
R20=[]
for s_ in ['D','A','B','C']:
    b_=BT[s_].dropna(subset=['sp','jump','runup','knee','trunk']); y=b_.sp.values; n=len(y)
    one=np.ones((n,1)); WD=pd.get_dummies(b_.ws,drop_first=True).astype(float).values
    cols={'jump':b_.jump.values[:,None],'runup':b_.runup.values[:,None],'knee':b_.knee.values[:,None],'trunk':b_.trunk.values[:,None]}
    MODS=[('grand mean only',one),('workshop only',np.hstack([one,WD])),('jump only',np.hstack([one,cols['jump']])),('peak run-up only',np.hstack([one,cols['runup']])),
          ('jump + workshop',np.hstack([one,cols['jump'],WD])),('peak run-up + workshop',np.hstack([one,cols['runup'],WD])),('jump + knee + trunk + workshop',np.hstack([one,cols['jump'],cols['knee'],cols['trunk'],WD]))]
    sst=((y-y.mean())**2).sum(); gm=_loo_np(y,one); sse_gm=((y-gm)**2).sum()
    for lab,X in MODS:
        pr=_loo_np(y,X); sse=((y-pr)**2).sum()
        R20.append(dict(scheme=s_,model=lab,n_bowlers=n,loo_R2_vs_full_sample_mean=1-sse/sst,loo_R2_vs_leave_one_out_grand_mean=1-sse/sse_gm,MAE_kmh=float(np.abs(y-pr).mean())))
R20=pd.DataFrame(R20); R20.to_csv(OUT+'/20_Held-out_prediction_baselines.csv',index=False)
B20_MD=['## 20 Held-out prediction, baselines','','Leave-one-bowler-out at bowler level (each bowler predicted from a model fitted on the other bowlers), all bowlers with all of speed, jump, peak run-up, knee and trunk. R2 is 1 minus the sum of squared prediction errors over the total sum of squares about the full-sample mean (the block 7 convention); the second R2 column uses the leave-one-out grand-mean prediction as the baseline instead. MAE is the mean absolute error in km/h. Bowlers used here need peak run-up and knee and trunk, so n can differ slightly from block 7.','','| Scheme | Model | n | LOO R2 (vs full-sample mean) | LOO R2 (vs LOO grand mean) | MAE (km/h) |','|---|---|---|---|---|---|']
B20_MD+=[f'| {r.scheme} | {r.model} | {r.n_bowlers} | {r.loo_R2_vs_full_sample_mean:.3f} | {r.loo_R2_vs_leave_one_out_grand_mean:.3f} | {r.MAE_kmh:.2f} |' for r in R20.itertuples()]; B20_MD.append('')

# ---- block 26: per-bowler tables for the paper's figures (added 27 Nov 2026; writes two new CSVs, changes nothing else; 26e_Example_bowlers_ball_by_ball.csv added later the same day) ----
def block26():
    b_=BT['D'].reset_index(drop=True)   # scheme D, the 44 bowlers of block 19; the bowler identity is dropped, rows carry a neutral index only
    T=pd.DataFrame({'row':np.arange(1,len(b_)+1),'workshop':b_.ws.values,'n_balls':b_.n.astype(int).values,'mean_ball_speed_kmh':b_.sp.values,'mean_jump_stride_speed_ms':b_.jump.values,'mean_peak_runup_speed_ms':b_.runup.values})
    T.to_csv(OUT+'/19b_Approach_speed_per_bowler.csv',index=False)
    g_=pd.read_csv(OUT+'/17c_Sequence_groups_per_bowler.csv'); rows=[]
    for gi,gl in enumerate(['CE','CU','MX']):
        z=g_[g_.group==gl]; v=z.mean_ball_speed_workshop_removed.values; n=len(v)
        rng_=np.random.default_rng(2600+gi); bm=rng_.choice(v,(5000,n)).mean(1) if n>=10 else None
        rows.append(dict(group=gl,n_bowlers=n,mean_ball_speed_raw=z.mean_ball_speed_raw.mean(),mean_ball_speed_workshop_removed=v.mean(),
            ci_lo=float(np.percentile(bm,2.5)) if bm is not None else np.nan,ci_hi=float(np.percentile(bm,97.5)) if bm is not None else np.nan,
            note='bootstrap over bowlers in the group, 5000 draws, seed '+str(2600+gi) if bm is not None else 'fewer than 10 bowlers, so no interval'))
    pd.DataFrame(rows).to_csv(OUT+'/17d_Group_means_workshop_removed.csv',index=False)
    # ---- 26e (added 27 Nov 2026): two example bowlers, ball by ball, for a figure. Scheme D, analysis balls. No workshop, no IDs, no dates.
    # Fixed rule. Hip before arm is the block 17 and 27 definition: in the suit's four-letter order code the letter H comes before the letter A.
    # Bowler A = the bowler with the most analysis balls among those whose balls are all hip first. Bowler B = the bowler with the most analysis balls among those whose hip-before-arm status changes between balls (the block 27 group "changes").
    # Ties on the number of balls are broken by the higher mean ball speed. Ball number = position of the ball in the bowler's balls ordered by capture session then ball index (as block 17 section i and block 27).
    t_=d.copy(); t_['bid']=t_['person_D']; o_=t_['General.KinematicSequenceOrder'].astype(str); t_['hba']=(o_.str.find('H')<o_.str.find('A')).astype(int)
    t_=t_.sort_values(['session_id','idx'],kind='mergesort'); g_=t_.groupby('bid')
    bw_=pd.DataFrame({'n':g_.size(),'k':g_.hba.sum(),'msp':g_.speed_kmph.mean()})
    cand_={'Bowler A':bw_[bw_.k==bw_.n],'Bowler B':bw_[(bw_.k>0)&(bw_.k<bw_.n)]}
    rows_=[]; info_=[]
    for lab_,z_ in cand_.items():
        top_=z_.sort_values(['n','msp'],ascending=[False,False]); assert len(top_)==1 or (top_.n.iloc[0],top_.msp.iloc[0])!=(top_.n.iloc[1],top_.msp.iloc[1]), 'tie after both rules'
        bid_=top_.index[0]; x_=t_[t_.bid==bid_]
        for i_,(oc_,hb_,sp_,js_) in enumerate(zip(x_['General.KinematicSequenceOrder'].astype(str),x_.hba,x_.speed_kmph,x_.jump),1):
            rows_.append(dict(bowler=lab_,ball_number=i_,order_code=oc_,hip_before_arm=int(hb_),ball_speed_kmh=float(sp_),jump_stride_speed_ms=float(js_)))
        info_.append((lab_,len(x_),int(x_.hba.sum()),x_['General.KinematicSequenceOrder'].nunique()))
    pd.DataFrame(rows_).to_csv(OUT+'/26e_Example_bowlers_ball_by_ball.csv',index=False)
    for lab_,n_,k_,c_ in info_: print('26e',lab_,'balls',n_,'hip first',k_,'distinct codes',c_)
block26()

# ---- block 21: yield and completeness ----
def block21():
    raw=load_raw()[0]; grp=raw['group'].astype(str)
    raw['g21']=grp
    raw['has_sp']=raw.speed_kmph.notna()
    ru=raw['General.MaxRunUpSpeed']; js=raw['Jump.StrideSpeed']
    raw['r_ru']=raw.has_sp&ru.between(300,900); raw['r_js']=raw.has_sp&js.between(300,900); raw['r_fl']=raw.has_sp&(raw['RunUp.FlightTimes'].apply(_mx)<=1000); raw['r_sp']=raw.has_sp&raw.speed_kmph.between(60,160)
    raw['r_all']=raw.r_ru&raw.r_js&raw.r_fl&raw.r_sp
    dd=d.copy(); dd['g21']=dd.ws
    order=[g for g in ['BLR001','DEL002','LDH001','RAI001','G2','G1','G3'] if g in set(raw.g21)]
    # archive file counts: read from a small stored table (computed once from the raw capture archive, which is not released)
    YC=pd.read_csv(os.path.join(AD,'yield_counts.csv')); arc={}; arc_extra=[]
    for r_ in YC.itertuples():
        if r_.kind=='other_folder': arc_extra.append((r_.group,int(r_.archive_total_files),int(r_.archive_suit_ball_files)))
        else: arc[r_.group]=(int(r_.archive_total_files),int(r_.archive_suit_ball_files))
    rows=[]
    for g in order:
        r_=raw[raw.g21==g]; z=dd[dd.g21==g]; pb=z.groupby('person_D').size()
        rows.append(dict(group=g,capture_sessions=r_.session_id.nunique(),suit_ball_rows=len(r_),rows_with_app_speed=int(r_.has_sp.sum()),pass_runup_300_900=int(r_.r_ru.sum()),pass_jump_300_900=int(r_.r_js.sum()),pass_flight_le_1000=int(r_.r_fl.sum()),pass_speed_60_160=int(r_.r_sp.sum()),pass_all_rules_check=int(r_.r_all.sum()),final_analysis_balls=len(z),bowlers_scheme_D=int(z.person_D.nunique()),balls_per_bowler_median=(float(pb.median()) if len(pb) else np.nan),balls_per_bowler_min=(int(pb.min()) if len(pb) else np.nan),balls_per_bowler_max=(int(pb.max()) if len(pb) else np.nan),matching_rate=(r_.has_sp.sum()/len(r_) if len(r_) else np.nan),archive_total_files=(arc.get(g,(np.nan,np.nan))[0]),archive_suit_ball_files=(arc.get(g,(np.nan,np.nan))[1])))
    for g,(tf_,sf_) in arc.items():
        if g not in order: rows.append(dict(group=g+' (archive folder only, not in deliveries file)',archive_total_files=tf_,archive_suit_ball_files=sf_))
    for e in arc_extra: rows.append(dict(group=e[0],archive_total_files=e[1],archive_suit_ball_files=e[2]))
    Y=pd.DataFrame(rows)
    tot=dict(group='All groups'); 
    for c in Y.columns[1:]:
        if c in ('balls_per_bowler_median','balls_per_bowler_min','balls_per_bowler_max','matching_rate'): continue
        tot[c]=Y[c].sum()
    pbA=dd.groupby('person_D').size(); tot['bowlers_scheme_D']=int(dd.person_D.nunique()); tot['balls_per_bowler_median']=float(pbA.median()); tot['balls_per_bowler_min']=int(pbA.min()); tot['balls_per_bowler_max']=int(pbA.max()); tot['matching_rate']=tot['rows_with_app_speed']/tot['suit_ball_rows']
    Y=pd.concat([Y,pd.DataFrame([tot])],ignore_index=True); Y.to_csv(OUT+'/21_Yield_by_group.csv',index=False)
    _yy=Y.iloc[:-1]; _yy=_yy[_yy.capture_sessions.notna()]; chk=bool((_yy.pass_all_rules_check.values==_yy.final_analysis_balls.values).all())
    # completeness of suit output columns on analysis balls
    cols=[c for c in dict.fromkeys(NUM) if c in dd.columns and pd.api.types.is_numeric_dtype(dd[c])]
    rows=[]
    for c in cols:
        v=dd[c]; vn=v.dropna(); mn=vn.min() if len(vn) else np.nan; mx=vn.max() if len(vn) else np.nan; nd_all=int(vn.nunique())
        for g in [x_ for x_ in ['BLR001','DEL002','LDH001','RAI001'] if x_ in set(dd.g21)]+['all four workshops']:
            z=dd if g=='all four workshops' else dd[dd.g21==g]; zv=z[c]; zn=zv.dropna()
            rows.append(dict(column=c,workshop=g,balls=len(z),share_non_missing=len(zn)/len(z),share_at_column_min=float((zn==mn).sum()/len(z)) if len(z) else np.nan,share_at_column_max=float((zn==mx).sum()/len(z)) if len(z) else np.nan,column_min=mn,column_max=mx,distinct_values=int(zn.nunique()),distinct_values_all_workshops=nd_all))
    C=pd.DataFrame(rows); C['share_at_a_limit']=C.share_at_column_min+C.share_at_column_max; C.to_csv(OUT+'/21_Column_completeness.csv',index=False)
    M=['## 21 Yield and completeness','','Rows are suit-ball rows in data/balls.csv (one per delivery with suit output). A row has an app speed when speed_kmph is present. Rule columns count rows with an app speed that pass each stated rule on its own (approach speed 300 to 900 for run-up and for jump, run-up flight time at most 1000 ms, speed 60 to 160 km/h); the final analysis balls are those passing all of them ('+('the check column matches the final count in every group' if chk else 'CHECK FAILED: rule counts and final balls differ')+'). Bowlers and balls per bowler are scheme D. Matching rate is rows with app speed divided by suit-ball rows. Trial groups carry neutral labels. Groups with no app speed contribute no analysis balls.','',
       '| Group | Capture sessions | Suit-ball rows | Rows with app speed | Run-up 300-900 | Jump 300-900 | Flight time <= 1000 | Speed 60-160 | Final analysis balls | Bowlers (D) | Balls per bowler median (range) | Matching rate | Archive files (total / suit-ball) |','|---|---|---|---|---|---|---|---|---|---|---|---|---|']
    for r in Y.itertuples():
        if r.capture_sessions!=r.capture_sessions:
            M.append(f'| {r.group} | | | | | | | | | | | | {int(r.archive_total_files)} / {int(r.archive_suit_ball_files)} |'); continue
        bp='' if r.balls_per_bowler_median!=r.balls_per_bowler_median else f'{r.balls_per_bowler_median:.0f} ({int(r.balls_per_bowler_min)}-{int(r.balls_per_bowler_max)})'
        af='' if r.archive_total_files!=r.archive_total_files else f'{int(r.archive_total_files)} / {int(r.archive_suit_ball_files)}'
        M.append(f'| {r.group} | {int(r.capture_sessions)} | {int(r.suit_ball_rows)} | {int(r.rows_with_app_speed)} | {int(r.pass_runup_300_900)} | {int(r.pass_jump_300_900)} | {int(r.pass_flight_le_1000)} | {int(r.pass_speed_60_160)} | {int(r.final_analysis_balls)} | {int(r.bowlers_scheme_D)} | {bp} | {r.matching_rate:.1%} | {af} |')
    M.append('')
    if len(arc):
        M+=['Raw archive counts: files in each group folder of the raw capture archive (counted once and stored in data/yield_counts.csv; the archive itself is not released). Suit-ball files are the per-delivery files in the Analytics folder of each group (file names of the form identifier.number). The archive holds '+str(sum(v[0] for v in arc.values())+sum(e[1] for e in arc_extra))+' files in total and '+str(sum(v[1] for v in arc.values()))+' suit-ball files (the last rows of the table list archive folders that have no rows in the deliveries file). ' +'The DEL002 archive holds more suit-ball files than the deliveries file has rows for that workshop; the archive counts are therefore an upper bound on yield for that workshop.','']
    zz=C[C.workshop!='all four workshops']
    worst=zz.groupby('column').agg(min_non_missing=('share_non_missing','min'),max_at_limit=('share_at_a_limit','max'),distinct_all=('distinct_values_all_workshops','first'))
    M+=['### Suit output columns on analysis balls, by workshop','','Shares are of analysis balls in each workshop; the column minimum and maximum are taken over all analysis balls. The full table (every column, every workshop) is in 21_Column_completeness.csv. Below: the 12 columns with the lowest worst-workshop completeness, then the 12 columns with most values at their limit among columns with more than 5 distinct values.','','| Column | Lowest share non-missing in a workshop | Highest share at column min or max in a workshop | Distinct values (all workshops) |','|---|---|---|---|']
    for c,r in worst.sort_values(['min_non_missing','max_at_limit'],ascending=[True,False]).head(12).iterrows(): M.append(f'| {c} | {r.min_non_missing:.1%} | {r.max_at_limit:.1%} | {int(r.distinct_all)} |')
    M+=['','| Column | Lowest share non-missing in a workshop | Highest share at column min or max in a workshop | Distinct values (all workshops) |','|---|---|---|---|']
    for c,r in worst[worst.distinct_all>5].sort_values('max_at_limit',ascending=False).head(12).iterrows(): M.append(f'| {c} | {r.min_non_missing:.1%} | {r.max_at_limit:.1%} | {int(r.distinct_all)} |')
    M.append('')
    return M,Y,C
B21_MD,Y21,C21=block21()
# ---- Block 23 (added 27 Nov 2026): do the four exported peak speeds rise outwards (hip < back < shoulder < arm)? Same set rules as block 17 S2. Its p-values are included in the block 22 test count (moved ahead of block 22 on 27 Nov 2026).
def _b23():
    import ast as _a
    from scipy import stats as _st
    raw=load_raw()[0]; g=raw['group'].astype(str)
    raw=raw[g.isin(WS4).values].copy()
    raw['ws']=raw['group'].astype(str)
    def ps(v):
        try: return [float(a) for a in _a.literal_eval(str(v)) if a is not None]
        except Exception: return []
    def mx(v):
        l=ps(v); return max(l) if l else np.nan
    k=raw['General.KinematicSequenceSpeeds'].apply(ps)
    for i,sg in enumerate('HBSA'): raw['pk'+sg]=k.apply(lambda v:v[i] if len(v)>i else np.nan)
    raw['fl']=raw['RunUp.FlightTimes'].apply(mx)
    W=raw[raw['General.MaxRunUpSpeed'].between(300,900)&raw['Jump.StrideSpeed'].between(300,900)]
    W=W[~(W.fl>1000)]; W=W[~(W.speed_kmph.notna()&~W.speed_kmph.between(60,160))]
    W=W.dropna(subset=['pkH','pkB','pkS','pkA']); W=W[(W[['pkH','pkB','pkS','pkA']]>0).all(1)]
    rows=[]
    for lab,D in [('All',W)]+[(w,D) for w,D in W.groupby('ws')]:
        r=dict(set=lab,n_balls=len(D))
        for sg in 'HBSA': r['median_peak_'+sg]=D['pk'+sg].median()
        r['share_B_gt_H']=(D.pkB>D.pkH).mean(); r['share_S_gt_B']=(D.pkS>D.pkB).mean(); r['share_A_gt_S']=(D.pkA>D.pkS).mean()
        r['median_ratio_B_H']=(D.pkB/D.pkH).median(); r['median_ratio_S_B']=(D.pkS/D.pkB).median(); r['median_ratio_A_S']=(D.pkA/D.pkS).median()
        r['share_all_rising']=((D.pkB>D.pkH)&(D.pkS>D.pkB)&(D.pkA>D.pkS)).mean(); r['share_all_falling']=((D.pkB<D.pkH)&(D.pkS<D.pkB)&(D.pkA<D.pkS)).mean()
        r['share_arm_largest']=(D[['pkH','pkB','pkS','pkA']].idxmax(axis=1)=='pkA').mean()
        r['check_H_equals_MaxFrontThighSpeed']=int((D.pkH==D['General.MaxFrontThighSpeed']).sum()); r['n_with_front_thigh']=int(D['General.MaxFrontThighSpeed'].notna().sum())
        r['check_A_equals_MaxArmRotationSpeed']=(D.pkA==D['General.MaxArmRotationSpeed']).mean()
        rows.append(r)
    M=W[W.speed_kmph.notna()]; lk=[]
    for c in ['pkH','pkB','pkS','pkA']:
        rr=_st.spearmanr(M[c],M.speed_kmph); lk.append(dict(measure=c,n_balls=len(M),spearman_rho=rr[0],p=rr[1]))
    M=M.assign(r=M.pkA/M.pkS); rr=_st.spearmanr(M.r,M.speed_kmph); lk.append(dict(measure='arm/shoulder ratio',n_balls=len(M),spearman_rho=rr[0],p=rr[1]))
    T=pd.DataFrame(rows); L=pd.DataFrame(lk); global B23L; B23L=L
    T.to_csv(OUT+'/23_Sequence_magnitude.csv',index=False); L.to_csv(OUT+'/23b_Sequence_magnitude_vs_speed.csv',index=False)
    md=['## 23 Sequence: do the peak sizes rise outwards?','','Whether peak sizes rise from hip to arm: each peak should be larger than the one before. Workshop balls with all four peaks, after the block 17 set rules; the link to speed uses balls with app speed (ball level, Spearman, no workshop adjustment). The p-values here are counted in block 22.','',T.round(3).to_markdown(index=False),'',L.round(3).to_markdown(index=False),'']
    return md
B23_MD=_b23()
# ================= BLOCK 25: sensitivity to the approach-speed rule (added 27 Nov 2026) =================
# Three ball sets. P = primary analysis balls (d). Q = P plus the one ball that the stride (jump) speed bound removes
# (all other rules applied). R = every ball with ball speed and a stride speed, no exclusion rule at all.
# Fixed seeds (crc32 of the label, as block 19). Reads d and helpers; changes no existing object. Its p-values are counted in block 22.
def block25():
    SEC25='25 Sensitivity to the approach-speed rule'; CATP='sensitivity variants'
    s_=open(os.path.join(RELEASE_DIR,'allparams.py')).read().split("rows=[]")[0]
    ns_={'RELEASE_DIR':RELEASE_DIR}; exec(s_,ns_)
    X=ns_['d'].copy()
    # the prefilter in allparams.py drops balls with peak run-up speed of 200 or less (the single ball with a reading of 0, whose run-up lists are empty).
    # For set R that ball is added back from the raw file with the columns this block needs (stride speed, ball speed, knee, trunk, order, IDs).
    rw_=load_raw()[0]; rw_=rw_[rw_.speed_kmph.notna()&rw_['Jump.StrideSpeed'].notna()&(rw_['General.MaxRunUpSpeed']<=200)].copy()
    rw_['TrunkFlex_FFCtoBR']=rw_['Release.ForwardBend']-rw_['FrontFootContact.ForwardBend']
    X=pd.concat([X,rw_[[c for c in rw_.columns if c in X.columns or c=='TrunkFlex_FFCtoBR']]]); assert X.index.is_unique
    X['ws']=X['group']
    X['sp']=X.speed_kmph; X['jump']=X['Jump.StrideSpeed']/100; X['runup']=X['General.MaxRunUpSpeed']/100
    X['knee']=pd.to_numeric(X['FrontFootContact.FrontFootKneeAngle'],errors='coerce'); X['trunk']=pd.to_numeric(X['TrunkFlex_FFCtoBR'],errors='coerce'); X['armpos']=pd.to_numeric(X['FrontFootContact.BowlingArmPosition'],errors='coerce')
    X['person_D']=[PD_MAP[k_] for k_ in zip(X.session_id,X.idx)]
    X['fl_max']=X['RunUp.FlightTimes'].apply(_mx)
    inQ=X['General.MaxRunUpSpeed'].between(300,900)&(X.fl_max<=1000)&X.sp.between(60,160)
    Pk=set(zip(d.session_id,d.idx)); Xk=pd.Series(list(zip(X.session_id,X.idx)),index=X.index)
    assert set(Xk[inQ&X['Jump.StrideSpeed'].between(300,900)])==Pk, 'rebuilt P differs from primary set'
    chkD=dict(zip(Xk,X.person_D)); assert all(chkD[k_]==v_ for k_,v_ in zip(zip(d.session_id,d.idx),d.person_D))
    Qf=X[inQ].copy(); Rf=X.copy(); Pf=d.copy()
    xrow=Qf.index[~Xk[Qf.index].isin(Pk)]; assert len(xrow)==1 and len(Qf)==len(Pf)+1 and len(Rf)==289
    xi=xrow[0]
    yrow=Rf.index[Rf['General.MaxRunUpSpeed']<=200]; assert len(yrow)==1
    yi=yrow[0]
    SETS={'P':Pf,'Q':Qf,'R':Rf}; SCHS=[('D','person_D'),('A','person_53')]
    SETLAB={'P':'P (primary, all rules)','Q':'Q (P plus the ball removed by the stride speed bound)','R':'R (no exclusion rule)'}
    ROWS=[]; FACT=[]
    def add(part,st,sc,measure,est=np.nan,lo=np.nan,hi=np.nan,p=np.nan,n=np.nan,note=''):
        ROWS.append(dict(part=part,set=st,scheme=sc,measure=measure,estimate=est,ci_lo=lo,ci_hi=hi,p=p,n=n,note=note))
        if p==p and p is not None: _pc(SEC25,CATP)
    def fact(item,sc,val,note=''): FACT.append(dict(item=item,scheme=sc,value=val,note=note))
    def btb(fr,col):
        t=fr.dropna(subset=[col]); g=t.groupby(col)
        return pd.DataFrame(dict(ws=g.ws.first(),n=g.size(),sp=g.sp.mean(),jump=g.jump.mean(),runup=g.runup.mean()))
    # ---- sets
    SETROWS=[]
    for st,fr in SETS.items():
        for sc,col in SCHS: SETROWS.append((st,sc,len(fr.dropna(subset=[col])),fr[col].nunique()))
    # ---- (a) facts about the removed balls
    pj=Pf.jump.values; med=float(np.median(pj)); mad=float(np.median(np.abs(pj-med))*1.4826)
    def facts_for(tag,i):
        r_=X.loc[i]
        fact(tag+' stride (jump) speed (m/s)','',float(r_.jump)); fact(tag+' peak run-up speed (m/s)','',float(r_.runup)); fact(tag+' ball speed (km/h)','',float(r_.sp)); fact(tag+' workshop','',str(r_.ws))
        fact(tag+' max run-up flight time (ms)','',float(r_.fl_max))
        fact(tag+' minimum stride speed of the other balls in P (m/s)','',float(pj.min())); fact(tag+' 1st percentile stride speed of the other balls in P (m/s)','',float(np.percentile(pj,1)))
        fact(tag+' median stride speed of P (m/s)','',med); fact(tag+' robust SD of P (1.4826 x MAD, m/s)','',mad)
        fact(tag+' robust SDs below the median of P','',float((med-r_.jump)/mad))
        for sc,col in SCHS:
            bid=r_[col]
            for nm,fr in [('Q',Qf),('R',Rf)]:
                fact(tag+f' other balls of the same bowler in {nm}',sc,int((fr[col]==bid).sum()-(1 if i in fr.index else 0)))
            if tag.startswith('ball X'):
                w_=Qf[Qf[col]==bid]; wo=w_.drop(index=i)
                fact(tag+' bowler mean stride speed with the ball (Q, m/s)',sc,float(w_.jump.mean())); fact(tag+' bowler mean stride speed without the ball (m/s)',sc,float(wo.jump.mean()) if len(wo) else np.nan,'' if len(wo) else 'no other ball')
                fact(tag+' bowler mean ball speed with the ball (Q, km/h)',sc,float(w_.sp.mean())); fact(tag+' bowler mean ball speed without the ball (km/h)',sc,float(wo.sp.mean()) if len(wo) else np.nan,'' if len(wo) else 'no other ball')
    facts_for('ball X (removed by the stride speed bound)',xi); facts_for('ball Y (peak run-up reading 0, removed by the prefilter; in R only)',yi)
    # ---- (b) bowler-level correlations
    def corr4(x,y,w,label):
        x=np.asarray(x,float); y=np.asarray(y,float); w=pd.factorize(np.asarray(w))[0]
        bc=_boot_corr(x,y,w,5000,_bseed(label)); xc,yc=_cen_a(x,w),_cen_a(y,w)
        est={'Spearman centred':stats.spearmanr(xc,yc),'Spearman uncentred':stats.spearmanr(x,y),'Pearson centred':stats.pearsonr(xc,yc),'Pearson uncentred':stats.pearsonr(x,y)}
        return [(m,float(r[0]),bc[m][0],bc[m][1],float(r[1])) for m,r in est.items()]
    BT25={}
    for st,fr in SETS.items():
        for sc,col in SCHS:
            b=btb(fr,col); BT25[(st,sc)]=b
            for ml,mc in [('jump stride speed','jump'),('peak run-up speed','runup')]:
                bb=btb(fr[fr.runup>0],col) if mc=='runup' else b
                nt='bowler level; centred = workshop means removed; bootstrap resamples bowlers, 5000 draws, seeded'+('; the ball with peak run-up 0 is excluded, its stride speed is not needed here' if (mc=='runup' and st=='R') else '')
                for m,e,lo,hi,p in corr4(bb[mc],bb.sp,bb.ws,f'25b|{ml}|{st}|{sc}'): add('b correlation',st,sc,ml+', '+m,e,lo,hi,p,len(bb),nt)
    # ---- (c) primary ball-level model, (d) OLS slope, (e) leave-one-bowler-out
    for st,fr in SETS.items():
        for sc,col in SCHS:
            fr2=fr.drop(columns=['o'],errors='ignore'); fr2=fr2.dropna(subset=[col])
            r=_fit(F1,_prep(fr2,col),C1)
            for k in ['jump_b','jump_w','knee_b','trunk_b']:
                v=r['co'].loc[k]; add('c primary model M1',st,sc,k,float(v.coef),float(v.lo),float(v.hi),float(v.p),r['n'],f'{r["nb"]} bowlers; {r["note"]}')
            b=BT25[(st,sc)].dropna(subset=['sp','jump'])
            m=smf.ols('sp~jump+C(ws)',b).fit(); ci=m.conf_int().loc['jump']
            add('d bowler-level OLS slope',st,sc,'slope of ball speed on stride speed with workshop (km/h per m/s)',float(m.params['jump']),float(ci[0]),float(ci[1]),float(m.pvalues['jump']),int(m.nobs),'')
            y=b.sp.values; n=len(y); one=np.ones((n,1)); WD=pd.get_dummies(b.ws,drop_first=True).astype(float).values; sst=((y-y.mean())**2).sum()
            for lab,Xm in [('jump + workshop',np.hstack([one,b.jump.values[:,None],WD])),('jump alone',np.hstack([one,b.jump.values[:,None]]))]:
                pr=_loo_np(y,Xm); sse=((y-pr)**2).sum()
                add('e leave-one-bowler-out',st,sc,lab+': MAE (km/h)',float(np.abs(y-pr).mean()),n=n,note='bowlers with ball speed and stride speed'); add('e leave-one-bowler-out',st,sc,lab+': R2 (vs full-sample mean)',float(1-sse/sst),n=n)
    # ---- (f) influence of the bowler containing ball X, set Q
    for sc,col in SCHS:
        b=BT25[('Q',sc)].dropna(subset=['sp','jump']); bid=Qf.loc[xi,col]; n=len(b)
        m=smf.ols('sp~jump+C(ws)',b).fit(); inf=m.get_influence(); ck=inf.cooks_distance[0]; hh=inf.hat_matrix_diag; pos=b.index.get_loc(bid)
        m2=smf.ols('sp~jump+C(ws)',b.drop(index=bid)).fit()
        add('f influence','Q',sc,'Cook distance of the bowler containing ball X',float(ck[pos]),n=n,note=f'rule of thumb 4/n = {4/n:.4f}; exceeds: {bool(ck[pos]>4/n)}')
        add('f influence','Q',sc,'leverage of the bowler containing ball X',float(hh[pos]),n=n,note=f'mean leverage (parameters/n) = {m.df_model+1:.0f}/{n} = {(m.df_model+1)/n:.4f}')
        add('f influence','Q',sc,'4/n rule of thumb for Cook distance',4/n,n=n)
        add('f influence','Q',sc,'rank of that bowler by Cook distance (1 = largest)',int((ck>ck[pos]).sum()+1),n=n); add('f influence','Q',sc,'bowlers with Cook distance above 4/n',int((ck>4/n).sum()),n=n)
        add('f influence','Q',sc,'slope with the bowler (km/h per m/s)',float(m.params['jump']),n=n); add('f influence','Q',sc,'slope without the bowler (km/h per m/s)',float(m2.params['jump']),n=n-1)
        ci2=m2.conf_int().loc['jump']; add('f influence','Q',sc,'slope without the bowler: 95% CI',float(m2.params['jump']),float(ci2[0]),float(ci2[1]),n=n-1)
    # ---- (g) consistency of hip and arm order against ball speed, P and Q, scheme D, bowlers with 4 or more balls
    for st in ['P','Q']:
        fr=SETS[st].copy(); o_=fr['General.KinematicSequenceOrder'].astype(str); fr['hba']=(o_.str.find('H')<o_.str.find('A')).astype(float)
        g=fr.groupby('person_D'); bt=pd.DataFrame(dict(ws=g.ws.first(),n=g.size(),sp=g.sp.mean(),E=g.hba.mean())); bt=bt[bt.n>=4].copy(); bt['C1']=np.maximum(bt.E,1-bt.E)
        w=pd.factorize(bt.ws,sort=True)[0]; x=bt.C1.values; y=bt.sp.values
        r_=stats.spearmanr(_cen_a(x,w),_cen_a(y,w)); bc=_boot_corr(x,y,w,5000,_bseed(f'25g|C1|{st}'))['Spearman centred']
        add('g consistency',st,'D','C1 (hip and arm order consistency) Spearman with ball speed, workshop means removed',float(r_[0]),bc[0],bc[1],float(r_[1]),len(bt),'bowlers with 4 or more balls')
        ce=int((bt.E>=1-1e-12).sum()); cu=int((bt.E<=1e-12).sum()); mx=len(bt)-ce-cu
        add('g consistency',st,'D','bowlers consistent in the expected order (hip before arm on every ball)',ce,n=len(bt)); add('g consistency',st,'D','bowlers consistent in the other order (arm before hip on every ball)',cu,n=len(bt)); add('g consistency',st,'D','bowlers whose order changes',mx,n=len(bt))
    # ---- outputs
    Rdf=pd.DataFrame(ROWS); Rdf.to_csv(OUT+'/25_Approach_speed_rule_sensitivity.csv',index=False)
    Fdf=pd.DataFrame(FACT); Fdf.to_csv(OUT+'/25b_Removed_ball_facts.csv',index=False)
    SD=pd.DataFrame(SETROWS,columns=['set','scheme','balls','bowlers']); SD.to_csv(OUT+'/25c_Ball_sets.csv',index=False)
    fm=lambda v:'' if (v is None or (isinstance(v,float) and v!=v)) else (f'{v:.3f}' if isinstance(v,(float,np.floating)) else str(v))
    M=['## '+SEC25,'','Tests how the main results change when the approach-speed rule (stride speed and peak run-up speed each between 3 and 9 m/s) is not applied. P is the primary analysis set. Q is P plus the one ball removed by the stride speed bound (peak run-up present and above 0, flight-time rule and ball-speed rule applied, no bound on stride speed). R is every ball with a ball speed and a stride speed and no exclusion rule at all (flight-time rule and ball-speed rule off; the ball with peak run-up 0 is kept wherever only stride speed is used and excluded from the peak run-up correlations). D is the 44-bowler primary count and A the capture-ID count. Specifications are those of blocks 0, 17, 19 and 20 (primary M1; bowler-level correlations with seeded bootstrap over bowlers, 5000 draws; bowler-level OLS with workshop; leave-one-bowler-out with the block 20 convention). Ball order in M1 is the rank within capture among the balls in each set. Every p-value in this block is counted in block 22, including those for set P that repeat blocks 0, 2 and 19. Rows are in 25_Approach_speed_rule_sensitivity.csv, 25b_Removed_ball_facts.csv and 25c_Ball_sets.csv.','','### Ball sets','','| Set | Scheme | Balls | Bowlers |','|---|---|---|---|']
    M+=[f'| {SETLAB[r.set]} | {r.scheme} | {r.balls} | {r.bowlers} |' for r in SD.itertuples()]+['','### (a) Facts about the removed balls (no identifiers)','','| Item | Scheme | Value | Note |','|---|---|---|---|']
    M+=[f'| {r.item} | {r.scheme} | {fm(r.value)} | {r.note} |' for r in Fdf.itertuples()]+['']
    TIT={'b correlation':'### (b) Bowler-level correlation with ball speed','c primary model M1':'### (c) Primary ball-level model M1 (random intercept per bowler)','d bowler-level OLS slope':'### (d) Bowler-level OLS slope','e leave-one-bowler-out':'### (e) Leave-one-bowler-out prediction','f influence':'### (f) Influence of the bowler containing ball X (set Q)','g consistency':'### (g) Consistency of hip and arm order against ball speed (scheme D, bowlers with 4 or more balls)'}
    for part,z in Rdf.groupby('part',sort=True):
        M+=[TIT[part],'','| Set | Scheme | Measure | Estimate | 95% CI | p | n | Note |','|---|---|---|---|---|---|---|---|']
        M+=[f'| {r.set} | {r.scheme} | {r.measure} | {fm(r.estimate)} | '+('' if r.ci_lo!=r.ci_lo else f'{r.ci_lo:.3f} to {r.ci_hi:.3f}')+f' | {fm(r.p) if r.p!=r.p or r.p>=0.001 else "<0.001"} | {"" if r.n!=r.n else int(r.n)} | {r.note if part!="c primary model M1" else ""} |' for r in z.itertuples()]+['']
    return M
B25_MD=block25()
# ================= BLOCK 27: checks raised by independent review (added 27 Nov 2026) =================
# Adds numbers a reviewer had computed by hand, so that they come from this script. Writes 27_Review_checks.csv (long format).
# Reads d, SCH, BT, R19 and the helpers of blocks 17 and 19 (_boot_corr, _bseed, _cen_a, _pc); changes no existing object and draws no random numbers outside its own seeded generators.
# Seeds: crc32 of a label (_bseed, as blocks 19 and 25). Bootstrap resamples bowlers, 5000 draws; shuffles 2000.
# Every p-value that this block computes itself (including section a (i), which repeats the block 17 partial rank correlation) is counted in block 22, category exploratory blocks, once per scheme.
# Section j copies existing rows of blocks 19 and 25 (not counted again) and computes the fastest-ball cut itself (counted).
def block27():
    from scipy import stats as _st
    from scipy.stats import norm as _nm
    B27='27 Review checks'; CAT27='exploratory blocks'; NB27=5000; NS27=2000
    rows27=[]
    def r27(sec,sc,meas,n=None,est=np.nan,lo=np.nan,hi=np.nan,p=np.nan,note='',count=True):
        rows27.append(dict(section=sec,scheme=sc,measure=meas,n=n,estimate=est,lo=lo,hi=hi,p=p,note=note))
        if count and p is not None and p==p: _pc(B27,CAT27)
    SCL=['D','A','B','C']
    WSN={'BLR001':'Bengaluru','LDH001':'Ludhiana','RAI001':'Raipur','DEL002':'Delhi'}
    def ballframe(s_):
        fr,col=SCH[s_]; t=fr.copy(); o=t['General.KinematicSequenceOrder'].astype(str)
        t['hba']=(o.str.find('H')<o.str.find('A')).astype(float)      # hip before arm, as block 17
        t['pkH']=pd.to_numeric(t['SEQ_peak1'],errors='coerce'); t['pkA']=pd.to_numeric(t['SEQ_peak4'],errors='coerce')
        return t.sort_values(['session_id','idx'],kind='mergesort'),col     # ball order = capture session then ball index, as block 17 section i
    def bowlers(t,col):
        g=t.groupby(col)
        b=pd.DataFrame(dict(ws=g.ws.first(),n=g.size(),k=g.hba.sum(),sp=g.sp.mean(),jump=g.jump.mean(),runup=g.runup.mean(),medH=g.pkH.median(),medA=g.pkA.median()))
        b=b[b.n>=4].copy(); b['E']=b.k/b.n
        # C1 = max(E, 1 - E) on bowlers with 4 or more balls, as block 17 section h, but computed from integer counts, max(k, n - k) / n, so that equal shares are exactly equal.
        # (Block 17 computes max(E, 1 - E) from a floating-point mean, whose last digit can differ between equal shares; that splits a tie and moves its rank correlations in the third or fourth decimal.)
        b['C1']=np.maximum(b.k,b.n-b.k)/b.n
        b['grp']=np.where(b.E>=1-1e-12,'always hip first',np.where(b.E<=1e-12,'always arm first','changes'))
        return b
    GRPS=['always hip first','always arm first','changes']
    BF={s_:ballframe(s_) for s_ in SCL}; BW={s_:bowlers(*BF[s_]) for s_ in SCL}
    fmt_u=lambda k:f'{k} draws undefined' if k else ''
    # ---------- a. partial Spearman of C1 with ball speed ----------
    SA='a partial Spearman of C1 with bowler mean ball speed'
    def pcorr_batch(w,G,y,x,cs):
        Bn,n=y.shape; cols=[np.ones((Bn,n))]+[(w==g).astype(float) for g in range(1,G)]+cs
        X=np.stack(cols,axis=2); Pi=np.linalg.pinv(X,rcond=1e-10)
        def res(v): return v-np.einsum('bnk,bk->bn',X,np.einsum('bkn,bn->bk',Pi,v))
        ra,rb=res(y),res(x); sa=np.sqrt((ra**2).sum(1)); sb=np.sqrt((rb**2).sum(1)); ok=(sa>1e-9)&(sb>1e-9)
        return np.where(ok,(ra*rb).sum(1)/np.where(ok,sa*sb,1.0),np.nan)
    def partial27(b,ctrls,seed):
        b=b.dropna(subset=['sp','C1']+ctrls); n=len(b); w=pd.factorize(b.ws,sort=True)[0]; G=int(w.max())+1
        Y=b.sp.values; Xv=b.C1.values; C=[b[c].values.astype(float) for c in ctrls]
        def run(ix): return pcorr_batch(w[ix],G,_rankdata(Y[ix],axis=1),_rankdata(Xv[ix],axis=1),[_rankdata(c[ix],axis=1) for c in C])
        r=float(run(np.arange(n)[None,:])[0]); k=(G-1)+len(C); df=n-2-k
        p=float(2*_st.t.sf(abs(r*np.sqrt(df/(1-r*r))),df))
        bs=run(np.random.default_rng(seed).integers(0,n,(NB27,n)))
        return r,p,df,k,float(np.nanpercentile(bs,2.5)),float(np.nanpercentile(bs,97.5)),int(np.isnan(bs).sum()),n
    SPECS=[('(i) workshop and number of balls',['n']),('(ii) workshop, number of balls and jump-stride approach speed',['n','jump']),
           ('(iii) workshop, number of balls and peak run-up speed (instead of jump-stride)',['n','runup']),
           ('(iv) workshop, number of balls, jump-stride approach speed, hip peak size and arm peak size (bowler medians)',['n','jump','medH','medA'])]
    NAMEC={'n':'rank of number of balls','jump':'rank of bowler mean jump-stride speed','runup':'rank of bowler mean peak run-up speed','medH':'rank of bowler median hip peak size','medA':'rank of bowler median arm peak size'}
    for s_ in SCL:
        b=BW[s_]
        for lab,ctrls in SPECS:
            sd_=_bseed(f'27a|{lab[:5]}|{s_}')
            r,p,df,k,lo,hi,nu,n=partial27(b,ctrls,sd_)
            r27(SA,s_,'partial Spearman rho of C1 with bowler mean ball speed, controls '+lab,n,r,lo,hi,p,f'ranks residualised on workshop dummies and {", ".join(NAMEC[c] for c in ctrls)}; {k} control terms, df = n - 2 - {k} = {df}; 95% interval: bootstrap over bowlers, {NB27} draws, seed {sd_}'+('; '+fmt_u(nu) if nu else ''))
    # check against block 17 (scheme D, controls workshop and number of balls): must reproduce its partial rank correlation to three decimals
    _z17=pd.read_csv(OUT+'/17_Sequence.csv'); _k='C1: consistency of hip/arm pairing, max(E, 1 - E): partial rank correlation with ball speed, n balls and workshop held fixed'
    _v17=float(pd.to_numeric(_z17[_z17.metric==_k].value).iloc[0]); _ia=[i for i,r_ in enumerate(rows27) if r_['scheme']=='D' and r_['measure'].endswith('(i) workshop and number of balls')][0]
    assert abs(_v17-rows27[_ia]['estimate'])<1e-3,('block 27 (a)(i) does not reproduce block 17',_v17,rows27[_ia]['estimate'])
    rows27[_ia]['note']+=f'; block 17 section h gives {_v17:.4f} (same measure; differs in the fourth decimal only because block 17 splits one tie in C1 through floating-point noise)'
    # ---------- helper: centred and uncentred Spearman with bootstrap interval ----------
    def corr27(x,y,ws,label):
        x=np.asarray(x,float); y=np.asarray(y,float); ws=np.asarray(ws); ok=~(np.isnan(x)|np.isnan(y)); x,y,ws=x[ok],y[ok],ws[ok]; n=len(x)
        if n<5: return None
        w=pd.factorize(ws,sort=True)[0]; bc=_boot_corr(x,y,w,NB27,_bseed(label)); xc,yc=_cen_a(x,w),_cen_a(y,w)
        rc=_st.spearmanr(xc,yc); ru=_st.spearmanr(x,y)
        return dict(n=n,centred=(float(rc[0]),bc['Spearman centred'][0],bc['Spearman centred'][1],float(rc[1])),uncentred=(float(ru[0]),bc['Spearman uncentred'][0],bc['Spearman uncentred'][1],float(ru[1])),seed=_bseed(label))
    NOTE_B=lambda c:f'Spearman rho of both variables with workshop means removed (centring recomputed within the rows used); 95% interval: bootstrap over bowlers, {NB27} draws, seed {c["seed"]}'
    SUB={'Bengaluru and Ludhiana only':['BLR001','LDH001'],'Raipur and Delhi only':['RAI001','DEL002']}
    # ---------- b. groups by workshop; C1 against speed within workshop pairs ----------
    SB='b sequence groups by workshop; C1 against speed within workshop pairs'
    for s_ in SCL:
        b=BW[s_]
        for w_ in WSN:
            z=b[b.ws==w_]; r27(SB,s_,f'bowlers with 4 or more balls, workshop {w_} ({WSN[w_]})',len(z),float(len(z)),note='count of bowlers',count=False)
            for g_ in GRPS: r27(SB,s_,f'bowlers {g_}, workshop {w_} ({WSN[w_]})',len(z),float((z.grp==g_).sum()),note='count of bowlers; n is the number of bowlers with 4 or more balls in the workshop',count=False)
        r27(SB,s_,'bowlers with 4 or more balls, all workshops',len(b),float(len(b)),note='count of bowlers',count=False)
        for g_ in GRPS: r27(SB,s_,f'bowlers {g_}, all workshops',len(b),float((b.grp==g_).sum()),note='count of bowlers',count=False)
        for sl,wl in SUB.items():
            z=b[b.ws.isin(wl)]; c=corr27(z.C1,z.sp,z.ws,f'27b|{sl}|{s_}')
            if c is None: r27(SB,s_,f'C1 against bowler mean ball speed, {sl}',len(z),note='fewer than 5 bowlers'); continue
            e,lo,hi,p=c['centred']; r27(SB,s_,f'Spearman rho of C1 with bowler mean ball speed (workshop-centred), {sl}',c['n'],e,lo,hi,p,NOTE_B(c))
    # ---------- c. C1 against bowler median peak sizes ----------
    SC='c C1 against bowler median peak sizes'
    for s_ in SCL:
        b=BW[s_]
        for sl,wl in [('all bowlers',None),('Bengaluru and Ludhiana only',['BLR001','LDH001'])]:
            z=b if wl is None else b[b.ws.isin(wl)]
            for col,nm in [('medA','arm peak size'),('medH','hip peak size')]:
                c=corr27(z[col],z.C1,z.ws,f'27c|{col}|{sl}|{s_}'); e,lo,hi,p=c['centred']
                r27(SC,s_,f'Spearman rho of C1 with bowler median {nm}, {sl} (workshop-centred)',c['n'],e,lo,hi,p,NOTE_B(c))
    # ---------- d. among bowlers whose order changes ----------
    SD_='d C1 against speed among bowlers whose order changes'
    for s_ in SCL:
        z=BW[s_][BW[s_].grp=='changes']; c=corr27(z.C1,z.sp,z.ws,f'27d|{s_}')
        for kind in ['centred','uncentred']:
            e,lo,hi,p=c[kind]; r27(SD_,s_,f'Spearman rho of C1 with bowler mean ball speed, bowlers whose order changes, {kind}',c['n'],e,lo,hi,p,(NOTE_B(c) if kind=='centred' else f'Spearman rho of the raw values; 95% interval: bootstrap over bowlers, {NB27} draws, seed {c["seed"]}'))
        # the same bowlers with the centring done over all bowlers with 4 or more balls first (so the reviewer's table can be matched), and with C1 left raw
        b_=BW[s_]; wa=pd.factorize(b_.ws,sort=True)[0]; mch=(b_.grp=='changes').values; ca=_cen_a(b_.C1.values,wa); sa=_cen_a(b_.sp.values,wa); z0=np.zeros(int(mch.sum()),int)
        for lab,xx in [('both C1 and speed centred over all bowlers with 4 or more balls, then restricted to the bowlers whose order changes',ca[mch]),('C1 raw, speed centred over all bowlers with 4 or more balls (mixed convention)',b_.C1.values[mch])]:
            c2=corr27(xx,sa[mch],z0,f'27d|{lab[:12]}|{s_}'); e,lo,hi,p=c2['uncentred']
            r27(SD_,s_,f'Spearman rho of C1 with bowler mean ball speed, bowlers whose order changes, {lab}',c2['n'],e,lo,hi,p,f'values centred before restricting, then plain Spearman; 95% interval: bootstrap over bowlers, {NB27} draws, seed {c2["seed"]}')
    # ---------- e. within bowlers with balls in both orders ----------
    SE_='e speed of minority-order against majority-order balls within bowlers'
    def e_est(Aa):
        tot=Aa[:,0]+Aa[:,2]; cnt=Aa[:,1]+Aa[:,3]; mu=tot/cnt
        dmin=(Aa[:,0]-Aa[:,1]*mu); dmaj=(Aa[:,2]-Aa[:,3]*mu)
        return np.array([dmin.sum()/Aa[:,1].sum()-dmaj.sum()/Aa[:,3].sum(),np.mean(Aa[:,0]/Aa[:,1]-Aa[:,2]/Aa[:,3]),dmin.sum()/Aa[:,1].sum()])
    def e_collect(t,col,minn):
        rec=[]; ties=0
        for _,z in t.groupby(col):
            if len(z)<minn: continue
            k1=float(z.hba.sum()); k0=len(z)-k1
            if k1==0 or k0==0: continue
            if k1==k0: ties+=1; continue
            mi=(z.hba.values!=(1.0 if k1>k0 else 0.0)); v=z.sp.values
            rec.append((v[mi].sum(),int(mi.sum()),v[~mi].sum(),int((~mi).sum())))
        return np.array(rec,float),ties
    for s_ in SCL:
        t,col=BF[s_]
        for minn,tag,full in [(4,'bowlers with 4 or more balls',True),(1,'all bowlers with balls in both orders, any number of balls',False)]:
            A,ties=e_collect(t,col,minn); nb=len(A); nbl=int(A[:,1].sum()+A[:,3].sum()); nmin=int(A[:,1].sum())
            sd_=_bseed(f'27e|{minn}|{s_}'); pt=e_est(A); ix=np.random.default_rng(sd_).integers(0,nb,(NB27,nb)); bt=np.array([e_est(A[i]) for i in ix])
            lo=np.percentile(bt,2.5,axis=0); hi=np.percentile(bt,97.5,axis=0)
            nt=f'{tag}: {nb} bowlers with balls in both orders and a clear majority order ({nbl} balls, {nmin} of them minority-order); {ties} further bowlers with an exact tie excluded; minority = the less frequent of hip before arm and arm before hip for that bowler; 95% interval: bowler-clustered bootstrap, {NB27} draws, seed {sd_}'
            r27(SE_,s_,f'{tag}: mean ball speed difference, minority-order minus majority-order balls (km/h), each ball taken from its bowler\'s own mean, pooled over balls',nbl,float(pt[0]),float(lo[0]),float(hi[0]),note=nt,count=False)
            if full:
                r27(SE_,s_,f'{tag}: same difference, averaged over bowlers (each bowler\'s minority mean minus majority mean, equal weight per bowler) (km/h)',nbl,float(pt[1]),float(lo[1]),float(hi[1]),note=nt,count=False)
                r27(SE_,s_,f'{tag}: mean deviation of minority-order balls from the bowler\'s own mean (km/h)',nmin,float(pt[2]),float(lo[2]),float(hi[2]),note=nt,count=False)
            r27(SE_,s_,f'{tag}: number of balls (n) and bowlers',nbl,float(nb),note=f'estimate = number of bowlers ({nb}); {nbl} balls, {nmin} minority-order and {nbl-nmin} majority-order; {ties} further bowlers with an exact tie excluded',count=False)
    # ---------- f. agreement on hip-before-arm between pairs of balls of one bowler: different sessions against one session ----------
    SF_='f agreement of hip-before-arm order within bowler: different sessions against one session'
    C2=lambda a:a*(a-1)/2
    for s_ in SCL:
        t,col=BF[s_]; t=t.dropna(subset=[col]); bid=pd.factorize(t[col])[0]; ses=pd.factorize(t.session_id)[0]
        bs=pd.factorize(pd.Series(bid*(int(ses.max())+1)+ses))[0]; nbs=int(bs.max())+1; nbw=int(bid.max())+1
        bs2bid=np.zeros(nbs,int); bs2bid[bs]=bid
        nsess=np.bincount(bs2bid,minlength=nbw)
        multi=nsess>1; wsc=pd.factorize(t.ws.values)[0]; gix=[np.where(wsc==g)[0] for g in range(int(wsc.max())+1)]
        def agree(v):
            c=np.bincount(bid*2+v,minlength=nbw*2).reshape(nbw,2); tot_a=C2(c[:,0])+C2(c[:,1]); tot_p=C2(c.sum(1))
            cs=np.bincount(bs*2+v,minlength=nbs*2).reshape(nbs,2)
            wa=np.bincount(bs2bid,weights=C2(cs[:,0])+C2(cs[:,1]),minlength=nbw); wp=np.bincount(bs2bid,weights=C2(cs.sum(1)),minlength=nbw)
            ca,cp=tot_a-wa,tot_p-wp
            return (ca[multi].sum()/cp[multi].sum(), wa[multi].sum()/wp[multi].sum(), wa.sum()/wp.sum(), cp[multi].sum(), wp[multi].sum(), wp.sum())
        v0=t.hba.values.astype(int); nm=int(multi.sum())
        if nm==0:
            r27(SF_,s_,'bowlers with more than one capture session',len(t),0.0,note='none, so no cross-session pairs',count=False); continue
        o=agree(v0); sd_=_bseed(f'27f|{s_}'); rng=np.random.default_rng(sd_); sh=np.empty(NS27); shw=np.empty(NS27)
        for i in range(NS27):
            q=np.arange(len(t))
            for ix_ in gix: q[ix_]=rng.permutation(ix_)
            a_=agree(v0[q]); sh[i]=a_[0]; shw[i]=a_[1]
        pv=float((sh>=o[0]-1e-12).mean())
        nt=f'{nm} bowlers have more than one capture session; hip-before-arm flag compared for pairs of balls of the same bowler; shuffles permute the flag across balls within workshop, {NS27} shuffles, seed {sd_}'
        r27(SF_,s_,'bowlers with more than one capture session',len(t),float(nm),note=f'of {nbw} bowlers',count=False)
        r27(SF_,s_,'agreement of pairs from different sessions (share of pairs with the same order of hip and arm)',int(o[3]),float(o[0]),note=nt+'; n = number of pairs',count=False)
        r27(SF_,s_,'agreement of pairs within one session, same bowlers',int(o[4]),float(o[1]),note=nt+'; n = number of pairs',count=False)
        r27(SF_,s_,'agreement of pairs within one session, all bowlers',int(o[5]),float(o[2]),note='n = number of pairs, all bowlers',count=False)
        r27(SF_,s_,'shuffled baseline for different-session agreement: mean (lo and hi = 2.5th and 97.5th percentile of shuffles)',int(o[3]),float(sh.mean()),float(np.percentile(sh,2.5)),float(np.percentile(sh,97.5)),note=nt,count=False)
        r27(SF_,s_,'permutation p for different-session agreement (share of shuffles at or above observed)',int(o[3]),float(o[0]),p=pv,note=nt)
        r27(SF_,s_,'shuffled baseline for within-session agreement of the same bowlers: mean (lo and hi = 2.5th and 97.5th percentile)',int(o[4]),float(shw.mean()),float(np.percentile(shw,2.5)),float(np.percentile(shw,97.5)),note=nt,count=False)
    # ---------- g. stability of the sequence group with the number of balls used ----------
    SG_='g group from first k balls against group from all balls'
    cls=lambda e:np.where(e>=1-1e-12,'H',np.where(e<=1e-12,'A','X'))
    for s_ in SCL:
        t,col=BF[s_]; t=t.dropna(subset=[col]); sz=t.groupby(col).size()
        for k in [3,4,5,6,8]:
            ids=sz[sz>=k+2].index; tt=t[t[col].isin(ids)]
            Ea=tt.groupby(col).hba.mean().reindex(ids); Ek=tt.groupby(col).head(k).groupby(col).hba.mean().reindex(ids)
            same=int((cls(Ea.values)==cls(Ek.values)).sum()); n=len(ids)
            r27(SG_,s_,f'k = {k}: share of bowlers with at least {k+2} balls whose group from the first {k} balls equals the group from all balls',n,(same/n) if n else np.nan,note=f'{same} of {n} bowlers; groups are always hip first, always arm first, changes; first balls by capture session then ball index',count=False)
    # ---------- h. expected shares from the Middleton thesis angular-velocity timings ----------
    SH_='h expected shares from the Middleton 2011 thesis angular-velocity timings'
    def pp(mp,sp_,md,sd_): return float(_nm.cdf((md-mp)/np.sqrt(sp_**2+sd_**2))*100)   # block 17 section j method
    # Source: Middleton 2011 PhD thesis (UWA). Timing of peak angular velocity as % of back-foot impact (0) to ball release (100).
    # Tuples are (group mean, between-bowler SD, within-bowler SD): means and between-bowler SDs from Table 5.4, thesis p. 95;
    # within-bowler SDs (mean of each bowler's SD over 20 balls, 12 bowlers per group) from Table 7.4, thesis p. 144.
    # Values as given in the independent review of the paper, item 1.
    # Elbow pronation has no within-bowler SD in Table 7.4 (None), so it has no per-ball row.
    TH={'amateur':{'pelvis':(69.5,8.3,3.95),'thorax':(74.8,5.8,2.61),'shoulder internal rotation':(75.9,16.7,10.85),'elbow extension':(59.3,34.0,14.49),'elbow pronation':(95.1,5.1,None),'wrist flexion':(95.2,3.3,3.87)},
        'high-performance':{'pelvis':(74.9,3.7,3.24),'thorax':(77.6,3.7,3.07),'shoulder internal rotation':(70.7,10.2,9.88),'elbow extension':(40.9,31.2,15.39),'elbow pronation':(92.8,8.7,None),'wrist flexion':(93.9,5.2,1.89)}}
    KIND={'shoulder internal rotation':'joint rotation speed','elbow extension':'joint rotation speed','elbow pronation':'joint rotation speed','wrist flexion':'joint rotation speed','thorax':'segment rotation speed, pelvis and thorax forward rotation'}
    SRC='Middleton 2011 thesis, Table 5.4 p. 95 (timing means and between-bowler SDs) and Table 7.4 p. 144 (within-bowler SDs); expected share with the pelvis peaking first, timings taken as normal and independent, as block 17 section j; authors\' estimate from group means, no individuals counted'
    for grp_,tab in TH.items():
        mp,sp_,wp=tab['pelvis']
        for dn in ['shoulder internal rotation','elbow extension','elbow pronation','wrist flexion','thorax']:
            md,sd_,wd=tab[dn]
            r27(SH_,'thesis',f'{grp_}: pelvis before {dn} ({KIND[dn]}), between bowlers (%)',None,pp(mp,sp_,md,sd_),note=SRC,count=False)
            if wd is not None: r27(SH_,'thesis',f'{grp_}: pelvis before {dn} ({KIND[dn]}), per ball (%)',None,pp(mp,np.sqrt(sp_**2+wp**2),md,np.sqrt(sd_**2+wd**2)),note=SRC+'; per ball adds each variable\'s within-bowler SD in quadrature to its between-bowler SD',count=False)
    # ---------- i. chance share ----------
    SI_='i chance share for one particular order of four items'
    r27(SI_,'n/a','chance share for one particular order of four items, 1/24 (%)',None,100.0/24,note='4! = 24 equally likely orders; share = 1/24',count=False)
    # ---------- j. approach-speed correlation with ball speed across every cut ----------
    SJ_='j approach-speed correlation with ball speed across cuts (Spearman)'
    FLD=[('jump-stride speed','jump stride speed'),('peak run-up speed','peak run-up speed')]; CEN=['centred','uncentred']
    cuts=[]
    def pick19(sect,sub,s_,key,cn):
        z=R19[(R19.section.str.startswith(sect))&(R19.scheme==s_)&(R19.subset==sub)&(R19.measure.str.startswith(key))&(R19.method==f'Spearman {cn}')]; assert len(z)==1
        z=z.iloc[0]; return (float(z.estimate),float(z.ci_lo),float(z.ci_hi),float(z.p),int(z.n))
    for s_ in SCL:
        cuts.append((f'scheme {s_}, all bowlers',s_,'copied from block 19 section 1',{(fl,cn):pick19('1 ','all bowlers',s_,key,cn) for fl,key in FLD for cn in CEN}))
    for w_ in sorted(BT['D'].ws.unique()):
        cuts.append((f'scheme D, without workshop {w_} ({WSN.get(w_,w_)})','D','copied from block 19 section 3',{(fl,cn):pick19('3 ','without workshop '+w_,'D',key,cn) for fl,key in FLD for cn in CEN}))
    R25=pd.read_csv(OUT+'/25_Approach_speed_rule_sensitivity.csv'); R25=R25[R25.part=='b correlation']
    SETN={'P':'with the approach-speed rule (set P, primary)','Q':'rule bound on stride speed lifted (set Q)','R':'without any exclusion rule (set R)'}
    def pick25(st,s_,key,cn):
        z=R25[(R25.set==st)&(R25.scheme==s_)&(R25.measure==f'{key}, Spearman {cn}')]; assert len(z)==1
        z=z.iloc[0]; return (float(z.estimate),float(z.ci_lo),float(z.ci_hi),float(z.p),int(z.n))
    for st in ['P','Q','R']:
        for s_ in ['D','A']:
            cuts.append((f'scheme {s_}, {SETN[st]}',s_,'copied from block 25 section b',{(fl,cn):pick25(st,s_,key,cn) for fl,key in FLD for cn in CEN}))
    for s_ in ['D','A']:
        fr,col=SCH[s_]; f1=fr.sort_values('sp',ascending=False,kind='mergesort').groupby(col).head(1).dropna(subset=['sp','jump','runup']); dd={}
        for fl,mc in [('jump-stride speed','jump'),('peak run-up speed','runup')]:
            c=corr27(f1[mc],f1.sp,f1.ws,f'27j|fastest|{mc}|{s_}')
            for cn in CEN: dd[(fl,cn)]=c[cn]+(c['n'],)
        cuts.append((f'scheme {s_}, each bowler\'s fastest ball only',s_,f'computed here (each bowler\'s fastest ball and its approach speeds; {NB27}-draw bootstrap over bowlers)',dd))
    for lab,s_,src,dd in cuts:
        for fl,_k in FLD:
            for cn in CEN:
                e,lo,hi,p,n=dd[(fl,cn)]; r27(SJ_,s_,f'{lab}: {fl}, {cn}',n,float(e),float(lo),float(hi),float(p),src,count=src.startswith('computed'))
    for fl,_k in FLD:
        for cn in CEN:
            vals=[(dd[(fl,cn)][0],lab) for lab,s_,src,dd in cuts]; lo_=min(vals,key=lambda x:x[0]); hi_=max(vals,key=lambda x:x[0])
            r27(SJ_,'all cuts',f'minimum across the {len(cuts)} cuts: {fl}, {cn}',None,float(lo_[0]),note='cut: '+lo_[1],count=False)
            r27(SJ_,'all cuts',f'maximum across the {len(cuts)} cuts: {fl}, {cn}',None,float(hi_[0]),note='cut: '+hi_[1],count=False)
    Z=pd.DataFrame(rows27); Z['n']=Z['n'].astype('Int64'); Z.to_csv(OUT+'/27_Review_checks.csv',index=False)
    # ---------- markdown ----------
    f3=lambda v:'' if v is None or v!=v else f'{v:.3f}'
    fp=lambda v:'' if v is None or v!=v else ('<0.001' if v<0.001 else f'{v:.3f}')
    M=['## 27 Checks raised by independent review','','Numbers an independent reviewer computed by hand, now produced by this script. Bowlers are those with 4 or more balls in each scheme (D primary, 44 bowlers; A 53 capture IDs; B 43; C 35). C1 = max(E, 1 - E), E the share of a bowler\'s balls with hip before arm. Workshop centring is recomputed within the rows used. Intervals are bootstrap over bowlers (5000 draws, fixed seeds). Partial Spearman p values use n - 2 - (number of control terms) degrees of freedom. The p-values computed in this block are counted in block 22 (exploratory blocks); section j copies existing rows of blocks 19 and 25 and counts only the fastest-ball cut. Full rows are in 27_Review_checks.csv.','']
    TT={SA:'(a) Partial Spearman of C1 with bowler mean ball speed',SB:'(b) Sequence groups by workshop; C1 against speed within workshop pairs',SC:'(c) C1 against bowler median peak sizes',SD_:'(d) C1 against speed among bowlers whose order changes',SE_:'(e) Minority-order against majority-order balls within bowlers',SF_:'(f) Agreement on hip-before-arm within bowler, different sessions against one session',SG_:'(g) Group from the first k balls against group from all balls',SH_:'(h) Expected shares from the Middleton 2011 thesis timings',SI_:'(i) Chance share of one particular order of four items',SJ_:'(j) Approach-speed correlation with ball speed across cuts'}
    for sec,tt in TT.items():
        z=Z[Z.section==sec]; M+=['### '+tt,'']
        if sec==SJ_:
            M+=['| Cut | n | jump-stride, centred (95% CI; p) | jump-stride, uncentred | peak run-up, centred | peak run-up, uncentred | Source |','|---|---|---|---|---|---|---|']
            for lab,s_,src,dd in cuts:
                cells=[]
                for fl,_k in FLD:
                    for cn in CEN: e,lo,hi,p,n=dd[(fl,cn)]; cells.append(f'{e:.3f} ({lo:.3f} to {hi:.3f}; {fp(p)})')
                M.append(f'| {lab} | {dd[(FLD[0][0],"centred")][4]} | '+' | '.join(cells)+f' | {src} |')
            M+=['','| Summary | Value | Cut |','|---|---|---|']+[f'| {r.measure} | {r.estimate:.3f} | {r.note[5:]} |' for r in z[z.scheme=='all cuts'].itertuples()]+['']
        else:
            M+=['| Scheme | Measure | n | Estimate | 95% interval | p | Note |','|---|---|---|---|---|---|---|']
            for r in z.itertuples():
                est=f'{r.estimate:.1f}' if sec in (SH_,SI_) else (f'{r.estimate:.0f}' if r.note.startswith('count') else f3(r.estimate))
                ci='' if r.lo!=r.lo else f'{r.lo:.3f} to {r.hi:.3f}'
                M.append(f'| {r.scheme} | {r.measure} | {"" if pd.isna(r.n) else int(r.n)} | {est} | {ci} | {fp(r.p)} | {r.note} |')
            M.append('')
    print('BLOCK27 rows',len(Z))
    return M
B27_MD=block27()

# ================= BLOCK 28: approach speed through the delivery stride (added 27 Nov 2026) =================
# Brings the run-up chain analysis that another session ran in a separate script (a separate chain check, outputs in rerun_extra) into this script. rerun_extra and that script are superseded and are not cited.
# Writes 28_Approach_speed_through_delivery.csv (long format: section, scheme, measure, n, estimate, lo, hi, p, note) and a markdown section. Reads d, SCH, MAIN and the helpers _MM, _bseed, _pc; changes no existing object.
# Four speeds in m/s (stride speeds divided by 100): peak run-up, jump stride, back-foot contact, front-foot contact. Drops are later minus earlier, as block 24.
# Within bowler = bowler-centred values, bowlers with 4 or more balls (the minimum is applied in each scheme). Intervals for within-bowler slopes are a bowler-clustered bootstrap, 2000 draws, one fixed seed per row (_bseed of a label, as blocks 19, 25 and 27).
# p-values for within-bowler slopes are cluster-robust (CR1) t tests with bowlers minus 1 degrees of freedom; between-bowler slopes use ordinary least squares as block 19 section 5. Every such p-value is counted in block 22 (exploratory blocks, once per scheme).
# Rows marked as comparison, the copy of block 0 and the published values carry no p-value and are not counted.
def block28():
    from scipy import stats as _st
    B28='28 Approach speed through delivery'; CAT28='exploratory blocks'; NB28=2000
    rows28=[]
    def r28(sec,sc,meas,n=None,est=np.nan,lo=np.nan,hi=np.nan,p=np.nan,note='',count=True):
        rows28.append(dict(section=sec,scheme=sc,measure=meas,n=n,estimate=est,lo=lo,hi=hi,p=p,note=note))
        if count and p is not None and p==p: _pc(B28,CAT28)
    SC28=['D','A','B','C']
    COLS28=collections.OrderedDict([('runup','General.MaxRunUpSpeed'),('jump','Jump.StrideSpeed'),('bfc','BackFootContact.StrideSpeed'),('ffc','FrontFootContact.StrideSpeed')])
    NM28={'runup':'peak run-up speed','jump':'jump stride speed','bfc':'back-foot contact speed','ffc':'front-foot contact speed'}
    FR28={}
    for s_ in SC28:
        fr,col=SCH[s_]; t=fr.copy(); t['bid']=t[col]
        for k,c in COLS28.items(): t['v_'+k]=t[c]/100.0
        t['ball']=t.speed_kmph; t['o_']=t.groupby('session_id').idx.rank(method='first')-1; t['o2_']=t.o_**2
        FR28[s_]=t.dropna(subset=['bid','ball']+['v_'+k for k in COLS28]).copy()
    def wfit(t,xs,y,minn,label,keep_note=True):
        # bowler-centred least squares of y on xs (coefficient of the first x is returned), bowlers with at least minn balls
        u=t[t.groupby('bid').bid.transform('size')>=minn]
        gid=pd.factorize(u.bid)[0]; G=int(gid.max())+1; k=len(xs)
        def cen_(v): v=np.asarray(v,float); return v-(np.bincount(gid,weights=v)/np.bincount(gid))[gid]
        Xc=np.column_stack([cen_(u[c]) for c in xs]); Yc=cen_(u[y])
        S=np.zeros((G,k,k)); s=np.zeros((G,k))
        for i in range(k):
            s[:,i]=np.bincount(gid,weights=Xc[:,i]*Yc,minlength=G)
            for j in range(k): S[:,i,j]=np.bincount(gid,weights=Xc[:,i]*Xc[:,j],minlength=G)
        St=S.sum(0); b=np.linalg.solve(St,s.sum(0)); e=Yc-Xc@b
        U=np.column_stack([np.bincount(gid,weights=Xc[:,i]*e,minlength=G) for i in range(k)]); br=np.linalg.inv(St); V=G/(G-1)*br@(U.T@U)@br
        p=float(2*_st.t.sf(abs(b[0]/np.sqrt(V[0,0])),G-1))
        seed=_bseed('28|'+label); ix=np.random.default_rng(seed).integers(0,G,(NB28,G))
        bb=np.einsum('bij,bj->bi',np.linalg.pinv(S[ix].sum(1)),s[ix].sum(1))[:,0]
        return dict(est=float(b[0]),lo=float(np.percentile(bb,2.5)),hi=float(np.percentile(bb,97.5)),p=p,n=int(len(u)),nb=G,sdx=float(Xc[:,0].std(ddof=1)),seed=seed)
    def wnote(r,extra=''): return f'{r["nb"]} bowlers; bowler-centred least squares; bowler-clustered bootstrap, {NB28} draws, seed {r["seed"]}; p is a cluster-robust (CR1) t test, {r["nb"]-1} degrees of freedom'+extra
    # ---------- a. medians and interquartile ranges ----------
    SA='a medians and interquartile ranges'
    q3=lambda v:(float(np.median(v)),float(np.percentile(v,25)),float(np.percentile(v,75)))
    for s_ in SC28:
        t=FR28[s_]
        for k in COLS28:
            v=t['v_'+k]
            m_,a_,b_=q3(v.values); r28(SA,s_,f'{NM28[k]} (m/s), per ball: median and interquartile range',len(v),m_,a_,b_,note='lo and hi are the 25th and 75th percentiles; same data and percentile rule as block 24 (scheme D agrees with block 24)',count=False)
            vb=v.groupby(t.bid).mean(); m_,a_,b_=q3(vb.values); r28(SA,s_,f'{NM28[k]} (m/s), per bowler mean: median and interquartile range',len(vb),m_,a_,b_,note='n is bowlers; each bowler\'s own balls are averaged first, all bowlers included',count=False)
        for lab,k0,k1 in [('peak run-up to jump stride','runup','jump'),('jump stride to back-foot contact','jump','bfc'),('back-foot contact to front-foot contact','bfc','ffc')]:
            ch=t['v_'+k1]-t['v_'+k0]; m_,a_,b_=q3(ch.values); r28(SA,s_,f'change {lab} (m/s, later minus earlier; a drop is a negative change), per ball',len(ch),m_,a_,b_,note='lo and hi are the 25th and 75th percentiles; scheme D agrees with block 24 section b',count=False)
            cb=ch.groupby(t.bid).mean(); m_,a_,b_=q3(cb.values); r28(SA,s_,f'change {lab} (m/s, later minus earlier), per bowler mean',len(cb),m_,a_,b_,note='n is bowlers; mean change of each bowler\'s balls first',count=False)
    # ---------- b. within bowler: later speeds on peak run-up ----------
    SB='b within bowler: later speed on peak run-up speed'
    BRES={}
    for s_ in SC28:
        for k in ['jump','bfc','ffc']:
            r=wfit(FR28[s_],['v_runup'],'v_'+k,4,f'{SB}|{s_}|{k}'); BRES[(s_,k)]=r
            r28(SB,s_,f'slope of {NM28[k]} on peak run-up speed, within bowler (m/s per m/s)',r['n'],r['est'],r['lo'],r['hi'],r['p'],wnote(r,'; n is balls'))
    for k in ['jump','bfc','ffc']:
        r=wfit(FR28['D'],['v_runup'],'v_'+k,1,f'{SB}|D|{k}|no minimum'); BRES[('Dall',k)]=r
        r28(SB,'D',f'comparison with rerun_extra X1d: slope of {NM28[k]} on peak run-up speed, within bowler, all 44 bowlers (no 4-ball minimum)',r['n'],r['est'],r['lo'],r['hi'],np.nan,f'{r["nb"]} bowlers; same estimate as the mixed model with bowler mean and bowler departure terms in rerun_extra (that model gives the same within-bowler coefficient as bowler-centred least squares); interval is a clustered bootstrap here; no p-value',count=False)
    # ---------- c. how much could be noise ----------
    SC_='c check on measurement noise'
    for s_ in SC28:
        for k in ['bfc','ffc']:
            r=wfit(FR28[s_],['v_jump'],'v_'+k,4,f'{SC_}|{s_}|{k}')
            r28(SC_,s_,f'slope of {NM28[k]} on jump stride speed, within bowler (m/s per m/s)',r['n'],r['est'],r['lo'],r['hi'],r['p'],wnote(r,'; n is balls'))
    ICC={}
    for s_ in SC28:
        t=FR28[s_]
        for k in COLS28:
            tt=t[['v_'+k,'ws','bid']].rename(columns={'v_'+k:'v'})
            mx=_MM('v~C(ws)',tt,groups=tt.bid).fit(reml=True); vb=mx.cov_re.iloc[0,0]; icc=float(vb/(vb+mx.scale)); ICC[(s_,k)]=icc
            r28(SC_,s_,f'single-ball ICC(1) of {NM28[k]}',len(tt),icc,note=f'{tt.bid.nunique()} bowlers; mixed model, workshop fixed, bowler random intercept (block 4 helper); share of variance between bowlers; no interval',count=False)
    for s_ in SC28:
        r=BRES[(s_,'jump')]
        r28(SC_,s_,'slope expected from noise alone in the peak run-up field',n=None,note='left blank. The attenuation of a within-bowler slope by noise in the starting measure equals the within-bowler reliability of that measure, which is the true within-bowler variance divided by the observed within-bowler variance. A single-ball ICC(1) is the between-bowler share of the variance and cannot give that quantity, because ball-to-ball variation in the true speed and measurement noise both sit in the within-bowler part. Splitting them needs repeated readings of the same ball, which this data does not have. No defensible formula applies, so no estimate is given',count=False)
        r28(SC_,s_,'implied noise share of the within-bowler variance in peak run-up if the true carry to the jump stride were 1 to 1 (1 minus the section b slope)',r['n'],1-r['est'],1-r['hi'],1-r['lo'],note='an implied value, not an expected one: the share of the within-bowler variance in the peak run-up field that noise would have to make up to produce the section b slope to the jump stride from a true slope of 1; interval is the section b interval turned around',count=False)
        r28(SC_,s_,'implied noise SD in peak run-up (m/s) for that share',r['n'],float(np.sqrt(max(1-r['est'],0))*r['sdx']),float(np.sqrt(max(1-r['hi'],0))*r['sdx']),float(np.sqrt(max(1-r['lo'],0))*r['sdx']),note=f'square root of the implied share times the within-bowler SD of peak run-up ({r["sdx"]:.3f} m/s, bowlers with 4 or more balls)',count=False)
    # ---------- d. between bowlers ----------
    SD='d between bowlers: later speed on peak run-up speed'
    for s_ in SC28:
        t=FR28[s_]; g=t.groupby('bid'); b=pd.DataFrame({k:g['v_'+k].mean() for k in COLS28}); b['ws']=g.ws.first(); b['nb_']=g.size()
        for k in ['jump','bfc','ffc']:
            for lab,fm in [('workshop means not removed',f'v_{k}~v_runup'),('workshop means removed',f'v_{k}~v_runup+C(ws)')]:
                bb=b.rename(columns={c:'v_'+c for c in COLS28}); m_=smf.ols(fm,bb).fit(); ci_=m_.conf_int().loc['v_runup']
                r28(SD,s_,f'slope of {NM28[k]} on peak run-up speed, bowler means, {lab} (m/s per m/s)',int(m_.nobs),float(m_.params['v_runup']),float(ci_[0]),float(ci_[1]),float(m_.pvalues['v_runup']),'n is bowlers; all bowlers; ordinary least squares with a parametric 95% interval, as block 19 section 5'+('; workshop fixed effects' if 'C(ws)' in fm else ''))
    # ---------- e. ball speed on each approach speed, within bowler ----------
    SE='e within bowler: ball speed on each approach speed'
    for s_ in SC28:
        for k in COLS28:
            r=wfit(FR28[s_],['v_'+k],'ball',4,f'{SE}|{s_}|{k}')
            r28(SE,s_,f'slope of ball speed (km/h) on {NM28[k]} (m/s), within bowler (km/h per m/s)',r['n'],r['est'],r['lo'],r['hi'],r['p'],wnote(r,'; n is balls'))
    r=wfit(FR28['D'],['v_jump'],'ball',1,f'{SE}|D|jump|no minimum')
    r28(SE,'D','comparison: slope of ball speed on jump stride speed, within bowler, all 44 bowlers (no 4-ball minimum)',r['n'],r['est'],r['lo'],r['hi'],np.nan,f'{r["nb"]} bowlers; bowler-centred; clustered bootstrap, {NB28} draws, seed {r["seed"]}; no p-value',count=False)
    r=wfit(FR28['D'],['v_jump','o_','o2_'],'ball',1,f'{SE}|D|jump|no minimum|order')
    r28(SE,'D','comparison: the same with ball order (linear and squared) also held, all 44 bowlers; coefficient of jump stride speed',r['n'],r['est'],r['lo'],r['hi'],np.nan,f'{r["nb"]} bowlers; ball order is the rank within capture, as the primary model; the primary model also holds front knee angle and trunk flexion within bowler; clustered bootstrap, {NB28} draws, seed {r["seed"]}; no p-value',count=False)
    _m=MAIN[('D','main','M1')]; _c=_m['co'].loc['jump_w']
    r28(SE,'D','copy from block 0: primary model M1 within-bowler term for jump stride speed (km/h per m/s)',_m['n'],float(_c.coef),float(_c.lo),float(_c.hi),float(_c.p),f'{_m["nb"]} bowlers; mixed model with ball order, front knee angle, trunk flexion and workshop; copied from block 0 and not counted again',count=False)
    # ---------- f. published comparison values ----------
    SF='f published comparison values'
    # Source: Felton PJ, Lister S, Worthington P, King MA (2019) Comparison of biomechanical characteristics between male and female elite fast bowlers. Journal of Sports Sciences 37(6), 665-670, doi 10.1080/02640414.2018.1522700.
    # Table 1 on page 667: horizontal centre of mass velocity (m/s), mean +/- SD, 20 male and 20 female elite bowlers. Back-foot contact: males 5.76 +/- 0.58, females 5.31 +/- 0.46. Front-foot contact: males 5.23 +/- 0.54, females 4.93 +/- 0.48.
    PUB=[('elite men','back-foot contact',5.76,0.58),('elite men','front-foot contact',5.23,0.54),('elite women','back-foot contact',5.31,0.46),('elite women','front-foot contact',4.93,0.48)]
    pubsrc='Felton, Lister, Worthington and King 2019, Journal of Sports Sciences 37(6), Table 1 on page 667; 20 bowlers per group; horizontal centre of mass velocity of the whole body from laboratory motion capture, a different quantity from the suit stride speed'
    for grp,pt,mu,sd in PUB: r28(SF,'published',f'published, different measure: {grp}, centre of mass speed at {pt} (m/s)',20,mu,note=f'SD {sd}; {pubsrc}',count=False)
    for grp,(a_,b_) in [('elite men',(5.76,5.23)),('elite women',(5.31,4.93))]:
        r28(SF,'published',f'published, different measure: {grp}, change in centre of mass speed from back-foot contact to front-foot contact (m/s, later minus earlier)',20,round(b_-a_,2),note='difference of the two tabulated group means; '+pubsrc,count=False)
    Z=pd.DataFrame(rows28); Z['n']=Z['n'].astype('Int64'); Z.to_csv(OUT+'/28_Approach_speed_through_delivery.csv',index=False)
    # ---------- markdown ----------
    f3=lambda v:'' if v is None or v!=v else f'{v:.3f}'
    fp=lambda v:'' if v is None or v!=v else ('<0.001' if v<0.001 else f'{v:.3f}')
    M=['## 28 Approach speed through the delivery stride','','Four approach speeds from the suit (stride speeds divided by 100, m/s): the fastest run-up stride, the jump stride, back-foot contact and front-foot contact. This block brings into the script the run-up chain analysis that another session ran separately; that session\'s script and its rerun_extra outputs are superseded and should not be cited. Within bowler means bowler-centred values for bowlers with 4 or more balls (D primary, 44 bowlers of whom '+str(BRES[('D','jump')]['nb'])+' qualify); the slope says how much of 1 m/s extra on the ball\'s peak run-up speed is still there at a later point. Intervals for within-bowler slopes are bowler-clustered bootstrap intervals (2000 draws, fixed seeds); p values are cluster-robust t tests. The p-values here are counted in block 22 (exploratory blocks). Full rows for all four schemes are in 28_Approach_speed_through_delivery.csv; the tables below show scheme D for section a and all schemes for the rest.','']
    TT={SA:'(a) Medians and interquartile ranges (scheme D)',SB:'(b) Within bowler: later speed on peak run-up speed',SC_:'(c) How much of (b) could be measurement noise',SD:'(d) Between bowlers: later speed on peak run-up speed',SE:'(e) Within bowler: ball speed on each approach speed',SF:'(f) Published comparison values'}
    for sec,tt in TT.items():
        z=Z[Z.section==sec]
        if sec==SA: z=z[z.scheme=='D']
        M+=['### '+tt,'']
        M+=['| Scheme | Measure | n | Estimate | Low | High | p | Note |','|---|---|---|---|---|---|---|---|']
        for r in z.itertuples(): M.append(f'| {r.scheme} | {r.measure} | {"" if pd.isna(r.n) else int(r.n)} | {f3(r.estimate)} | {f3(r.lo)} | {f3(r.hi)} | {fp(r.p)} | {r.note if (sec in (SC_,SF) or "comparison" in r.measure or "copy" in r.measure) else ""} |')
        M.append('')
    print('BLOCK28 rows',len(Z),'qualifying bowlers D',BRES[('D','jump')]['nb'])
    return M
B28_MD=block28()

# ================= BLOCK 29: checks raised by outside review (added 27 Nov 2026) =================
# An outside reviewer raised checks that can be answered from data already held. Writes 29_Outside_review_checks.csv (long format: section, scheme, group, measure, n, estimate, lo, hi, p, note) and a markdown section.
# Reads d, SCH, MAIN and the helpers _bseed, _boot_corr, _cen_a, _pc, _mx and the files written by blocks 17 and 27 (for agreement checks); changes no existing object. No names file or bowler name is read or printed in this block: bowler identity is used only through the scheme columns already in d.
# Seeds: _bseed(label) = crc32 of a label, as blocks 19, 25, 27 and 28 (the chance simulation in section f uses seed 1760, the seed block 17 uses). Bootstrap draws: 2000 (sections b, d, g), 5000 (section e and the correlations in section d); permutations: 10000.
# Sections a, b, g, h, i and j are computed once (ball level, or bowler clusters in scheme D). Sections c, d, e and f are computed for all four bowler schemes (D primary, 44 bowlers; A 53 capture IDs; B 43; C 35).
# Every p-value that this block computes itself is counted in block 22, category exploratory blocks (copies of block 0 terms in section j are not counted again).
def block29():
    from scipy import stats as _st
    from scipy.stats import norm as _nm
    from scipy.optimize import minimize as _minimize
    from scipy.special import betaln as _betaln
    import ast as _ast
    B29='29 Outside review checks'; CAT29='exploratory blocks'; NBt=2000; NB5=5000; NPm=10000
    rows29=[]
    def r29(sec,sc,grp,meas,n=None,est=np.nan,lo=np.nan,hi=np.nan,p=np.nan,note='',count=True):
        rows29.append(dict(section=sec,scheme=sc,group=grp,measure=meas,n=n,estimate=est,lo=lo,hi=hi,p=p,note=note))
        if count and p is not None and p==p: _pc(B29,CAT29)
    SEG=[('hip','SEQ_peak1','pkH'),('back','SEQ_peak2','pkB'),('shoulder','SEQ_peak3','pkS'),('arm','SEQ_peak4','pkA')]
    WSL=['BLR001','DEL002','LDH001','RAI001']
    WSN={'BLR001':'Bengaluru','DEL002':'Delhi','LDH001':'Ludhiana','RAI001':'Raipur'}
    PAIRS=collections.OrderedDict([('Delhi with Raipur',['DEL002','RAI001']),('Bengaluru with Ludhiana',['BLR001','LDH001'])])
    SCL=['D','A','B','C']
    def flags(df):
        o=df['General.KinematicSequenceOrder'].astype(str)
        return pd.DataFrame({'hba':(o.str.find('H')<o.str.find('A')).astype(float),'bba':(o.str.find('B')<o.str.find('A')).astype(float),'hbb':(o.str.find('H')<o.str.find('B')).astype(float)},index=df.index)
    # ---- analysis balls (the 280 of scheme D) and all suit rows of the four workshops (463) ----
    D=d.copy(); D=pd.concat([D,flags(D)],axis=1)
    for _,c1,c2 in SEG: D[c2]=pd.to_numeric(D[c1],errors='coerce')
    raw=load_raw()[0]; g_=raw['group'].astype(str)
    R4=raw[g_.isin(WS4).values].copy()
    R4['ws']=R4['group'].astype(str)
    def _parse(v):
        try: return [float(a) for a in _ast.literal_eval(str(v)) if a is not None]
        except Exception: return []
    ks=R4['General.KinematicSequenceSpeeds'].apply(_parse)
    for i,(_,_c,c2) in enumerate(SEG): R4[c2]=ks.apply(lambda v,i=i:v[i] if len(v)>i else np.nan)
    R4=pd.concat([R4,flags(R4)],axis=1); R4['fl_max']=R4['RunUp.FlightTimes'].apply(_mx); R4['matched']=R4.speed_kmph.notna()
    assert len(R4)==Y21.loc[Y21.group.isin(WSL),'suit_ball_rows'].sum() and int(R4.matched.sum())==Y21.loc[Y21.group.isin(WSL),'rows_with_app_speed'].sum(),'block 29: four-workshop row counts differ from block 21'
    # ---- helpers ----
    def pct_ci(v):
        v=np.asarray(v,float); v=v[~np.isnan(v)]
        return (float(np.percentile(v,2.5)),float(np.percentile(v,97.5))) if len(v) else (np.nan,np.nan)
    def boot_p(v):
        v=np.asarray(v,float); v=v[~np.isnan(v)]
        return float(min(1.0,2*(min(int((v<=0).sum()),int((v>=0).sum()))+1)/(len(v)+1))) if len(v) else np.nan
    def clus(ids):
        codes,_u=pd.factorize(np.asarray(ids)); order=np.argsort(codes,kind='mergesort'); cnt=np.bincount(codes)
        return np.split(order,np.cumsum(cnt)[:-1])
    def cboot(splits,fn,B,seed):
        rng=np.random.default_rng(seed); k=len(splits); ix=rng.integers(0,k,(B,k)); out=None
        for i in range(B):
            v=np.atleast_1d(fn(np.concatenate([splits[j] for j in ix[i]])))
            if out is None: out=np.full((B,len(v)),np.nan)
            out[i]=v
        return out
    def rho_c(x,y,w):
        x=np.asarray(x,float); y=np.asarray(y,float); w=pd.factorize(np.asarray(w))[0]
        xc,yc=_cen_a(x,w),_cen_a(y,w)
        if np.std(xc)<1e-12 or np.std(yc)<1e-12: return np.nan
        return float(np.corrcoef(_rankdata(xc),_rankdata(yc))[0,1])
    f4=lambda v:'' if v is None or v!=v else f'{v:.4g}'
    # =============== a. ceilings in the peak rotation speeds ===============
    SA='a ceilings in the peak rotation speeds'
    CEIL_RULE='visible ceiling by the stated rule: at least 10% of the balls lie within 2% of the workshop maximum, or at least 3 balls sit exactly at the maximum value'
    MAXS={}
    for sl,fr in [('analysis balls',D),('all suit rows, four workshops',R4)]:
        for sg,_c,c in SEG:
            for w in WSL:
                v=fr.loc[fr.ws==w,c].dropna().values.astype(float); n=len(v); mx=float(v.max()); p95,p99=np.percentile(v,[95,99])
                near=float((v>=0.98*mx).mean()); atmx=int((v==mx).sum()); top=v[v>=p95]; dist=int(len(np.unique(top))); MAXS[(sl,sg,w)]=mx
                vis=1.0 if (near>=0.10 or atmx>=3) else 0.0; gp=f'{sl}: {sg} peak, {w} ({WSN[w]})'
                for meas,val in [('minimum',float(v.min())),('median',float(np.median(v))),('95th percentile',float(p95)),('99th percentile',float(p99)),('maximum',mx),
                                 ('median as a share of the maximum',float(np.median(v)/mx)),('share of balls within 2% of the workshop maximum (at or above 0.98 x maximum)',near),('number of balls exactly at the maximum',float(atmx)),
                                 ('number of balls in the top 5% (at or above the 95th percentile)',float(len(top))),('number of distinct values among the top 5% of balls',float(dist)),(CEIL_RULE+' (1 = yes, 0 = no)',vis)]:
                    r29(SA,'n/a',gp,meas,n,val,note='peak rotation speed in the suit\'s units (deg/s); percentiles by linear interpolation',count=False)
    for sl in ['analysis balls','all suit rows, four workshops']:
        num=max(MAXS[(sl,'arm','BLR001')],MAXS[(sl,'arm','LDH001')]); den=max(MAXS[(sl,'arm','DEL002')],MAXS[(sl,'arm','RAI001')])
        r29(SA,'n/a',f'ratio, {sl}','arm peak maximum, Bengaluru and Ludhiana over Delhi and Raipur',None,num/den,note=f'larger of the two workshop maxima in Bengaluru and Ludhiana ({num:.0f}) over the larger of the two in Delhi and Raipur ({den:.0f})',count=False)
        for a_ in ['BLR001','LDH001']:
            for b_ in ['DEL002','RAI001']:
                r29(SA,'n/a',f'ratio, {sl}',f'arm peak maximum, {a_} over {b_}',None,MAXS[(sl,'arm',a_)]/MAXS[(sl,'arm',b_)],note=f'{MAXS[(sl,"arm",a_)]:.0f} over {MAXS[(sl,"arm",b_)]:.0f}',count=False)
    r29(SA,'n/a','reference values','square root of 3',None,float(np.sqrt(3)),note='reference value only',count=False)
    r29(SA,'n/a','reference values','2',None,2.0,note='reference value only',count=False)
    # =============== b. order by workshop and closeness to the ceiling ===============
    SB='b order by workshop and closeness to the ceiling'
    FLG=[('hba','hip before arm'),('bba','back before arm'),('hbb','hip before back')]
    grp_defs=[(f'{WSN[w]} ({w})',[w]) for w in WSL]+[(k+' (pair)',v) for k,v in PAIRS.items()]+[('all four workshops',WSL)]
    for gl,wl in grp_defs:
        z=D[D.ws.isin(wl)]; gg=z.groupby('session_id'); cnt=gg[[f for f,_ in FLG]].sum().values; nn=gg.size().values; k=len(nn)
        ix=np.random.default_rng(_bseed(f'29b|session|{gl}')).integers(0,k,(NBt,k)); s=cnt[ix].sum(1)/nn[ix].sum(1)[:,None]; lo,hi=np.percentile(s,[2.5,97.5],axis=0)
        for j,(f,lab) in enumerate(FLG):
            r29(SB,'D',gl,'share of balls with '+lab,len(z),float(z[f].mean()),float(lo[j]),float(hi[j]),note=f'analysis balls; {k} capture sessions; 95% interval: bootstrap over capture sessions, {NBt} draws, seed {_bseed(f"29b|session|{gl}")}',count=False)
    P1=PAIRS['Bengaluru with Ludhiana']; P0=PAIRS['Delhi with Raipur']
    Dm=D[D.ws.isin(P1+P0)]; bw=Dm.groupby('person_D').agg(ws=('ws','first'),n=('hba','size'),hba=('hba','sum'),bba=('bba','sum'),hbb=('hbb','sum'))
    isP1=bw.ws.isin(P1).values; K=bw[['hba','bba','hbb']].values.astype(float); N=bw.n.values.astype(float); m1=int(isP1.sum()); m0=int((~isP1).sum()); nbw=len(bw)
    obs=K[isP1].sum(0)/N[isP1].sum()-K[~isP1].sum(0)/N[~isP1].sum()
    sdb=_bseed('29b|pairdiff|bootstrap'); rg=np.random.default_rng(sdb); K1,N1,K0,N0=K[isP1],N[isP1],K[~isP1],N[~isP1]
    i1=rg.integers(0,m1,(NBt,m1)); i0=rg.integers(0,m0,(NBt,m0)); bd=K1[i1].sum(1)/N1[i1].sum(1)[:,None]-K0[i0].sum(1)/N0[i0].sum(1)[:,None]
    sdp=_bseed('29b|pairdiff|permutation'); perm=np.argsort(np.random.default_rng(sdp).random((NPm,nbw)),axis=1)[:,:m1]
    kp=K[perm].sum(1); np_=N[perm].sum(1)[:,None]; pdf=kp/np_-(K.sum(0)-kp)/(N.sum()-np_)
    pp_=(np.abs(pdf)>=np.abs(obs)-1e-12).mean(0)
    for j,(f,lab) in enumerate(FLG):
        lo,hi=pct_ci(bd[:,j])
        r29(SB,'D','Bengaluru with Ludhiana minus Delhi with Raipur','difference in share of balls with '+lab,len(Dm),float(obs[j]),lo,hi,float(pp_[j]),f'{m1} bowlers in Bengaluru with Ludhiana and {m0} in Delhi with Raipur (all analysis balls, ball-weighted shares); 95% interval: bowler-clustered bootstrap within each pair, {NBt} draws, seed {sdb}; p: permutation of the pair label across bowlers, {NPm} shuffles, two-sided, seed {sdp}')
    for sg,c in [('arm','pkA'),('hip','pkH')]:
        D['sh_'+sg]=D[c]/D.groupby('ws')[c].transform('max')
    NEAR=0.95
    for sg in ['arm','hip']:
        for gl,wl in [(f'{WSN[w]} ({w})',[w]) for w in WSL]+[(k+' (pair)',v) for k,v in PAIRS.items()]:
            z=D[D.ws.isin(wl)]; near=(z['sh_'+sg]>=NEAR).values; hv=z.hba.values; spl=clus(z.person_D.values)
            nn_,nr_=int(near.sum()),int((~near).sum()); ceils='; '.join(f'{w} {D.loc[D.ws==w,dict((a,c) for a,_,c in SEG)[sg]].max():.0f}' for w in wl)
            def fd(ii,near=near,hv=hv):
                a=near[ii]; return (hv[ii][a].mean() if a.any() else np.nan)-(hv[ii][~a].mean() if (~a).any() else np.nan)
            sh_n=float(hv[near].mean()) if nn_ else np.nan; sh_r=float(hv[~near].mean()) if nr_ else np.nan
            sd_=_bseed(f'29b|near|{sg}|{gl}'); bs=cboot(spl,fd,NBt,sd_)[:,0]; lo,hi=pct_ci(bs); pbs=boot_p(bs); small=(nn_<5 or nr_<5); nund=int(np.isnan(bs).sum())
            if small: lo=hi=pbs=np.nan
            r29(SB,'D',gl,f'{sg} peak within 5% of the workshop {sg} ceiling: share of balls with hip before arm, near ceiling (n balls near)',nn_,sh_n,note=f'ceiling = workshop maximum on the analysis balls ({ceils}); {nn_} balls at or above 0.95 x ceiling',count=False)
            r29(SB,'D',gl,f'{sg} peak within 5% of the workshop {sg} ceiling: share of balls with hip before arm, the rest (n balls rest)',nr_,sh_r,note='balls below 0.95 x ceiling',count=False)
            r29(SB,'D',gl,f'{sg} peak within 5% of the workshop {sg} ceiling: difference in share with hip before arm, near ceiling minus the rest',len(z),(sh_n-sh_r) if (nn_ and nr_) else np.nan,lo,hi,pbs,(f'only {min(nn_,nr_)} balls on the smaller side (fewer than 5): estimate shown, no interval and no p' if small else f'95% interval: bowler-clustered bootstrap, {NBt} draws, seed {sd_}, {nund} draws undefined; p: two-sided bootstrap p, 2 x (smaller tail count + 1) / (draws + 1)'))
            x=z['sh_'+sg].values; w_=z.ws.values
            def fr_(ii,x=x,hv=hv,w_=w_): return rho_c(x[ii],hv[ii],w_[ii])
            est=rho_c(x,hv,w_); sd2=_bseed(f'29b|rho|{sg}|{gl}'); bs2=cboot(spl,fr_,NBt,sd2)[:,0]; lo,hi=pct_ci(bs2)
            r29(SB,'D',gl,f'Spearman rho between the {sg} peak as a share of its workshop ceiling and hip before arm (workshop-centred)',len(z),est,lo,hi,boot_p(bs2),f'ball level, both variables with workshop means removed, then ranked; 95% interval: bowler-clustered bootstrap, {NBt} draws, seed {sd2}; p: two-sided bootstrap p as above')
    # =============== frames for the bowler-level sections ===============
    FRM={}
    for s_ in SCL:
        fr,col=SCH[s_]; t=fr.copy(); t=pd.concat([t,flags(t)],axis=1); t['bid']=t[col]; FRM[s_]=t[t.bid.notna()].copy()
    def bowl(t):
        g=t.groupby('bid'); b=pd.DataFrame(dict(ws=g.ws.first(),n=g.size(),k=g.hba.sum(),sp=g.sp.mean())); b=b[b.n>=4].copy()
        b['E']=b.k/b.n; b['C1']=np.maximum(b.k,b.n-b.k)/b.n
        b['grp']=np.where(b.E>=1-1e-12,'always hip first',np.where(b.E<=1e-12,'always arm first','changes')); return b
    BWt={s_:bowl(FRM[s_]) for s_ in SCL}
    # =============== c. consistent bowlers by workshop pair ===============
    SC='c consistent bowlers by workshop pair'
    _z27=pd.read_csv(OUT+'/27_Review_checks.csv'); GR=['always hip first','always arm first','changes']
    for s_ in SCL:
        t=FRM[s_]; b=BWt[s_]
        cm=D.groupby('ws').pkA.max(); t=t.assign(sh_arm=t.SEQ_peak4/t.ws.map(cm))
        for gl,wl in [(k+' (pair)',v) for k,v in PAIRS.items()]+[('all four workshops',WSL)]:
            bz=b[b.ws.isin(wl)]
            r29(SC,s_,gl,'bowlers with 4 or more balls',len(bz),float(len(bz)),note='count of bowlers',count=False)
            for g_ in GR:
                ids=bz.index[bz.grp==g_]; tz=t[t.bid.isin(ids)]; v=tz.sh_arm.values
                r29(SC,s_,gl,f'bowlers {g_}',len(bz),float(len(ids)),note='count of bowlers; n is bowlers with 4 or more balls in the group of workshops',count=False)
                r29(SC,s_,gl,f'{g_}: median arm peak as a share of its workshop ceiling (balls of these bowlers)',len(tz),float(np.median(v)) if len(v) else np.nan,note=f'{len(ids)} bowlers; ceiling = workshop maximum arm peak on the analysis balls',count=False)
                r29(SC,s_,gl,f'{g_}: share of balls with the arm peak within 5% of its workshop ceiling',len(tz),float((v>=NEAR).mean()) if len(v) else np.nan,note=f'{int((v>=NEAR).sum())} of {len(tz)} balls',count=False)
        for g_ in GR:
            zz=_z27[(_z27.section=='b sequence groups by workshop; C1 against speed within workshop pairs')&(_z27.scheme==s_)&(_z27.measure==f'bowlers {g_}, all workshops')]
            assert len(zz)==1 and int(round(zz.estimate.iloc[0]))==int((b.grp==g_).sum()),('block 29 group counts differ from block 27 section b',s_,g_)
    # =============== d. consistency with the number of balls equalised ===============
    SD_='d consistency with the number of balls equalised'
    for s_ in SCL:
        t=FRM[s_]; b=BWt[s_]
        harr={bid:z.hba.values for bid,z in t.groupby('bid')}
        for kk in [4,5,6]:
            bk=b[b.n>=kk]; m=len(bk); w=pd.factorize(bk.ws,sort=True)[0]; G=int(w.max())+1
            sd_=_bseed(f'29d|{s_}|{kk}'); rg=np.random.default_rng(sd_); X=np.empty((NBt,m))
            for j,bid in enumerate(bk.index):
                a=harr[bid]; idx=np.argsort(rg.random((NBt,len(a))),axis=1)[:,:kk]; kc=a[idx].sum(1); X[:,j]=np.maximum(kc,kk-kc)/kk
            Xc=X.copy()
            for g in range(G):
                mk=(w==g); Xc[:,mk]=X[:,mk]-X[:,mk].mean(1,keepdims=True)
            yc=_cen_a(bk.sp.values,w); ry=_rankdata(yc); ry=ry-ry.mean(); RX=_rankdata(Xc,axis=1); RX=RX-RX.mean(1,keepdims=True)
            den=np.sqrt((RX**2).sum(1)*(ry**2).sum()); rho=np.divide(RX@ry,den,out=np.full(NBt,np.nan),where=den>0); und=int(np.isnan(rho).sum()); okr=rho[~np.isnan(rho)]
            obs=rho_c(bk.C1.values,bk.sp.values,bk.ws.values)
            nt=f'{m} bowlers with {kk} or more balls; each draw takes {kk} of a bowler\'s balls at random without replacement and computes C1 = max(share hip before arm, share arm first) on them; Spearman rho with bowler mean ball speed (all of the bowler\'s balls, workshop means removed, over these bowlers); {NBt} draws, seed {sd_}'+(f'; {und} draws undefined' if und else '')
            r29(SD_,s_,f'{kk} balls per bowler','mean over draws of the Spearman rho of equal-n C1 with bowler mean ball speed',m,float(okr.mean()),float(np.percentile(okr,2.5)),float(np.percentile(okr,97.5)),note=nt+'; lo and hi are the 2.5th and 97.5th percentiles of rho across draws',count=False)
            r29(SD_,s_,f'{kk} balls per bowler','share of draws with a positive correlation',m,float((okr>0).mean()),note=nt,count=False)
            r29(SD_,s_,f'{kk} balls per bowler','comparison: Spearman rho of C1 on all of each bowler\'s balls with bowler mean ball speed, the same bowlers (workshop-centred)',m,obs,note='same measure as block 17 section h and block 27 for the bowlers with 4 or more balls when the number of balls is 4',count=False)
        b4=BWt[s_]; w4=pd.factorize(b4.ws,sort=True)[0]
        for lab,xv,yv in [('C1 with number of balls',b4.C1.values,b4.n.values.astype(float)),('number of balls with bowler mean ball speed',b4.n.values.astype(float),b4.sp.values)]:
            sd_=_bseed(f'29d|{s_}|{lab}'); bc=_boot_corr(xv,yv,w4,NB5,sd_)['Spearman centred']; xc_,yc_=_cen_a(xv,w4),_cen_a(yv,w4); rr=_st.spearmanr(xc_,yc_)
            r29(SD_,s_,'bowlers with 4 or more balls','Spearman rho, '+lab+' (workshop-centred)',len(b4),float(rr[0]),bc[0],bc[1],float(rr[1]),f'both variables with workshop means removed; 95% interval: bootstrap over bowlers, {NB5} draws, seed {sd_}')
        # agreement check with block 17 section h (scheme D): C1 with speed, workshop-centred
    _z17=pd.read_csv(OUT+'/17_Sequence.csv'); _k17='C1: consistency of hip/arm pairing, max(E, 1 - E): Spearman rho with ball speed (workshop-centred)'
    _v17=float(pd.to_numeric(_z17[_z17.metric==_k17].value).iloc[0]); _o29=rho_c(BWt['D'].C1.values,BWt['D'].sp.values,BWt['D'].ws.values)
    assert abs(_v17-_o29)<2e-3,('block 29 C1 rho differs from block 17',_v17,_o29)
    r29(SD_,'D','bowlers with 4 or more balls','agreement check: Spearman rho of C1 with bowler mean ball speed in block 17 section h (workshop-centred)',len(BWt['D']),_v17,note=f'this block computes {_o29:.4f} for the same measure; the two can differ in the third or fourth decimal because block 17 splits one tie in C1 through floating-point noise (see block 27)',count=False)
    # =============== e. consistency measures that allow for the number of balls ===============
    SE='e consistency measures that allow for the number of balls'
    for s_ in SCL:
        t=FRM[s_]; b=BWt[s_]; p0=t.groupby('ws').hba.mean(); m=len(b); w=pd.factorize(b.ws,sort=True)[0]
        pv_=np.array([_st.binomtest(int(k_),int(n_),float(p0[w_])).pvalue for k_,n_,w_ in zip(b.k.values,b.n.values,b.ws.values)])
        sc1=-np.log10(pv_); kk=b.k.values.astype(float); nn=b.n.values.astype(float)
        def nll(th):
            a_,b_=np.exp(th); return -float(np.sum(_betaln(kk+a_,nn-kk+b_)-_betaln(a_,b_)))
        th0=np.log([1.0,1.0]); fit=_minimize(nll,th0,method='Nelder-Mead',bounds=[(-7,9),(-7,9)],options=dict(xatol=1e-10,fatol=1e-12,maxiter=20000,maxfev=20000))
        a_,b_=np.exp(fit.x); post=(a_+kk)/(a_+b_+nn); sc2=np.abs(post-0.5)
        for lab,v,nm in [('minus log10 of the exact two-sided binomial probability of the bowler\'s hip-before-arm count against the pooled share in the bowler\'s workshop',sc1,'binomial'),('empirical-Bayes shrunken share of balls with hip before arm, distance from one half',sc2,'empirical Bayes')]:
            sd_=_bseed(f'29e|{s_}|{nm}'); bc=_boot_corr(v,b.sp.values,w,NB5,sd_)['Spearman centred']; xc_,yc_=_cen_a(v,w),_cen_a(b.sp.values,w); rr=_st.spearmanr(xc_,yc_)
            extra=(f'binomial test is scipy binomtest, two-sided (minimum-likelihood method); pooled share of balls with hip before arm in each workshop (all balls of that workshop in the scheme): '+', '.join(f'{WSN.get(k_,k_)} {v_:.3f}' for k_,v_ in p0.items())) if nm=='binomial' else f'beta-binomial prior fitted by maximum likelihood on the {m} bowlers (alpha {a_:.3f}, beta {b_:.3f}, prior mean {a_/(a_+b_):.3f}; optimizer converged {bool(fit.success)}); score = |(alpha + hip-before-arm count) / (alpha + beta + number of balls) - 0.5|'
            r29(SE,s_,'bowlers with 4 or more balls','Spearman rho of '+lab+' with bowler mean ball speed (workshop-centred)',m,float(rr[0]),bc[0],bc[1],float(rr[1]),f'both variables with workshop means removed; 95% interval: bootstrap over bowlers, {NB5} draws, seed {sd_}; '+extra)
        r29(SE,s_,'bowlers with 4 or more balls','comparison: Spearman rho of C1 with bowler mean ball speed (workshop-centred)',m,rho_c(b.C1.values,b.sp.values,b.ws.values),note='the block 17 and 27 measure, same bowlers',count=False)
    # =============== f. chance expectation for bowlers always arm first ===============
    SF='f chance expectation for bowlers always arm first'
    for s_ in SCL:
        t=FRM[s_]; b=BWt[s_]; pp=float(t.hba.mean()); nv=b.n.values.astype(int); nb=len(b)
        X=np.random.default_rng(1760).binomial(nv[None,:],pp,size=(10000,nb)); sm=(X==0).sum(1); ob=int((b.k.values==0).sum())
        nt=f'each ball independently has hip before arm with the pooled share {pp:.4f} of all {len(t)} balls in the scheme; each bowler keeps his own number of balls; 10000 simulations, seed 1760 (the block 17 simulation); arm first on every ball = hip before arm on no ball'
        r29(SF,s_,'bowlers with 4 or more balls','observed number of bowlers with arm before hip on every ball',nb,float(ob),note=nt,count=False)
        r29(SF,s_,'bowlers with 4 or more balls','expected number by chance, mean of simulations (lo and hi = 2.5th and 97.5th percentile, the 95% range)',nb,float(sm.mean()),float(np.percentile(sm,2.5)),float(np.percentile(sm,97.5)),note=nt,count=False)
        r29(SF,s_,'bowlers with 4 or more balls','share of simulations with 3 or more such bowlers',nb,float((sm>=3).mean()),note=nt,count=False)
        r29(SF,s_,'bowlers with 4 or more balls','share of simulations with at least the observed number',nb,float((sm>=ob).mean()),note=nt,count=False)
        if s_=='D':
            zk=_z17[_z17.metric=='hip before arm, bowlers with it on no ball: expected by chance, mean of 10000 simulations (seed 1760)']; assert len(zk)==1 and abs(float(zk.value.iloc[0])-sm.mean())<1e-9,'block 29 chance simulation differs from block 17'
    # =============== g. matched against unmatched suit rows ===============
    SG='g matched against unmatched suit rows'
    R4['ru_ok']=(R4['General.MaxRunUpSpeed']>=300)&(R4['General.MaxRunUpSpeed']<=900); R4['js_ok']=(R4['Jump.StrideSpeed']>=300)&(R4['Jump.StrideSpeed']<=900)
    R4['appr_ok']=R4.ru_ok&R4.js_ok; R4['fl_bad']=R4.fl_max>1000
    KEEP=R4[R4.appr_ok&~R4.fl_bad].copy()
    KEEP['jump_ms']=KEEP['Jump.StrideSpeed']/100; KEEP['runup_ms']=KEEP['General.MaxRunUpSpeed']/100
    FLD=[('jump-stride approach speed (m/s)','jump_ms'),('peak run-up speed (m/s)','runup_ms'),('front-knee angle at foot contact (degrees)','FrontFootContact.FrontFootKneeAngle'),('arm peak rotation speed (deg/s)','pkA'),('hip peak rotation speed (deg/s)','pkH'),('share with hip before arm','hba')]
    for gl,wl in [('all four workshops',WSL)]+[(f'{WSN[w]} ({w})',[w]) for w in WSL]:
        sub=R4[R4.ws.isin(wl)]
        for mt,ml in [(True,'matched (app speed present)'),(False,'unmatched (no app speed)')]:
            s2=sub[sub.matched==mt]; n0=len(s2)
            r29(SG,'n/a',f'{gl}: {ml}','suit rows before the two rules',n0,float(n0),note='all suit rows of the group',count=False)
            r29(SG,'n/a',f'{gl}: {ml}','removed by the approach-speed rule (run-up or stride speed outside 3 to 9 m/s)',n0,float((~s2.appr_ok).sum()),note=f'of which run-up speed outside the range {int((~s2.ru_ok).sum())}, stride speed outside the range {int((~s2.js_ok).sum())}, each counted on its own',count=False)
            r29(SG,'n/a',f'{gl}: {ml}','removed by the flight-time rule (largest run-up flight time above 1000 ms), applied after the approach-speed rule',int(s2.appr_ok.sum()),float((s2.appr_ok&s2.fl_bad).sum()),note='the same order of rules as block 17',count=False)
            r29(SG,'n/a',f'{gl}: {ml}','rows kept after the two rules',n0,float((s2.appr_ok&~s2.fl_bad).sum()),note='',count=False)
            if gl=='all four workshops':
                for fl_,col_ in FLD:
                    src={'jump_ms':'Jump.StrideSpeed','runup_ms':'General.MaxRunUpSpeed'}.get(col_,col_)
                    r29(SG,'n/a',f'{gl}: {ml}',f'rows with {fl_} missing, before the rules',n0,float(s2[src].isna().sum()),note='count of missing values',count=False)
        K2=KEEP[KEEP.ws.isin(wl)]; mm=K2.matched.values; spl=clus(K2.session_id.values); sdg=_bseed(f'29g|{gl}')
        def fdiff(ii,K2=K2,mm=mm):
            a=mm[ii]; out=np.full(len(FLD),np.nan)
            if a.any() and (~a).any():
                for j,(_,c) in enumerate(FLD):
                    v=K2[c].values[ii]; out[j]=(v[a].mean()-v[~a].mean()) if c=='hba' else (np.nanmedian(v[a])-np.nanmedian(v[~a]))
            return out
        bs=cboot(spl,fdiff,NBt,sdg)
        for j,(fl_,c) in enumerate(FLD):
            va=K2.loc[K2.matched,c].dropna().values.astype(float); vu=K2.loc[~K2.matched,c].dropna().values.astype(float)
            qa=np.percentile(va,[25,50,75]); qu=np.percentile(vu,[25,50,75])
            r29(SG,'n/a',f'{gl}: matched',fl_+(': share' if c=='hba' else ': median and interquartile range'),len(va),float(va.mean()) if c=='hba' else float(qa[1]),float(qa[0]),float(qa[2]),note='lo and hi are the 25th and 75th percentiles (for the share, estimate is the share and lo and hi are 25th and 75th percentiles of the 0/1 values)',count=False)
            r29(SG,'n/a',f'{gl}: unmatched',fl_+(': share' if c=='hba' else ': median and interquartile range'),len(vu),float(vu.mean()) if c=='hba' else float(qu[1]),float(qu[0]),float(qu[2]),note='as above',count=False)
            e=(va.mean()-vu.mean()) if c=='hba' else (np.median(va)-np.median(vu)); lo,hi=pct_ci(bs[:,j]); pr=_st.mannwhitneyu(va,vu,alternative='two-sided',method='asymptotic').pvalue
            r29(SG,'n/a',f'{gl}: matched minus unmatched',fl_+(': difference in shares' if c=='hba' else ': difference in medians'),len(va)+len(vu),float(e),lo,hi,float(pr),f'{len(va)} matched and {len(vu)} unmatched rows; 95% interval: bootstrap over capture sessions ({len(spl)} sessions), {NBt} draws, seed {sdg}; p: rank-sum (Mann-Whitney) test, two-sided, normal approximation')
    km=KEEP[KEEP.matched]; chk=set(zip(km.session_id,km.idx))==set(zip(d.session_id,d.idx))
    r29(SG,'n/a','all four workshops: matched','check: matched rows kept equal the analysis balls (same capture and ball index)',len(km),float(chk),note=f'{len(km)} matched rows kept after the approach-speed and flight-time rules against {len(d)} analysis balls; the speed-range rule (60 to 160 km/h) is not applied here and removes none of them in block 17',count=False)
    # =============== h. elbow flexion at its limit ===============
    SH='h elbow flexion at its limit'; EC='Release.ElbowFlexion'
    for gl,wl in [('all four workshops',WSL)]+[(f'{WSN[w]} ({w})',[w]) for w in WSL]:
        z=D[D.ws.isin(wl)][EC].dropna(); n=len(z)
        r29(SH,'D',gl,'minimum of the field',n,float(z.min()),note='analysis balls',count=False); r29(SH,'D',gl,'maximum of the field',n,float(z.max()),note='analysis balls',count=False)
        vc=z.value_counts().sort_index(ascending=False)
        for val,c in vc.items(): r29(SH,'D',gl,f'balls at the value {val:g}',n,float(c),note=f'share of balls {c/n:.3f}',count=False)
        r29(SH,'D',gl,'distinct values',n,float(z.nunique()),note='analysis balls',count=False)
    z=R4[EC].dropna(); r29(SH,'n/a','all suit rows, four workshops','balls at the field maximum '+f'({z.max():g})',len(z),float((z==z.max()).sum()),note=f'share {(z==z.max()).mean():.3f}; minimum of the field {z.min():g}',count=False)
    # =============== i. expected shares with correlated timings ===============
    SI_='i expected shares with correlated timings'
    RHO=[0.0,0.3,0.5,0.7]
    def ppc(mp,sp_,md,sd_,r): return float(_nm.cdf((md-mp)/np.sqrt(sp_**2+sd_**2-2*r*sp_*sd_))*100)
    from scipy.stats import t as _tt
    nF=34; tq=float(_tt.ppf(0.975,nF-1)); FER=[('pelvis',26.0,2.5),('thorax',39.2,1.5),('upper arm',90.8,2.49)]
    NOTE_I='authors\' estimate from published group means; no study counted individuals; timings taken as normal with the stated correlation between the two timings'
    FRD=[('printed spread read as SD (primary reading)',lambda v:v),('printed spread read as SE with n = 34 (SD = value x sqrt(34))',lambda v:v*np.sqrt(nF)),(f'printed spread read as 95% half-width with n = 34 (SD = value x sqrt(34) / t, t = {tq:.3f})',lambda v:v*np.sqrt(nF)/tq)]
    z17=pd.read_csv(OUT+'/17_Sequence.csv'); z27=_z27[_z27.section.str.startswith('h expected shares')]
    for rd,fn in FRD:
        for (a,ma,sa),(b,mb,sb) in [(FER[0],FER[1]),(FER[0],FER[2])]:
            for r in RHO:
                v=ppc(ma,fn(sa),mb,fn(sb),r)
                r29(SI_,'n/a',f'Ferdinands, Kersting and Marshall 2013, skilled bowlers; {rd}',f'{a} before {b}, correlation between timings {r:g}: expected share (%)',None,round(v,4),note=f'{a} {ma} (printed spread {sa}) against {b} {mb} (printed spread {sb}); SD used {fn(sa):.2f} and {fn(sb):.2f}; '+NOTE_I,count=False)
                if r==0:
                    kz=z17[(z17.section=='j expected shares, authors\' estimates')&(z17.set.str.contains('Ferdinands'))&z17.set.str.contains(rd.split(' (')[0],regex=False)&(z17.metric.str.contains(f'expected share of bowlers with {a} peaking first',regex=False))&(z17.metric.str.contains(f'against {b} {mb}',regex=False))]
                    assert len(kz)==1 and abs(float(kz.value.iloc[0])-round(v,4))<1e-9,('block 29 correlation 0 row differs from block 17 section j',rd,a,b)
    TH29=[('amateur','pelvis',(69.5,8.3,3.95),'thorax',(74.8,5.8,2.61)),('high-performance','pelvis',(74.9,3.7,3.24),'thorax',(77.6,3.7,3.07)),('amateur','pelvis',(69.5,8.3,3.95),'shoulder internal rotation',(75.9,16.7,10.85))]
    for grp_,a,(mp,sp_,wp),b,(md,sd_,wd) in TH29:
        for rd,s_a,s_b in [('between bowlers, SD as printed (Table 5.4)',sp_,sd_),('per ball, within-bowler SD added in quadrature (Table 7.4)',np.sqrt(sp_**2+wp**2),np.sqrt(sd_**2+wd**2))]:
            for r in RHO:
                v=ppc(mp,s_a,md,s_b,r)
                r29(SI_,'n/a',f'Middleton 2011 thesis, {grp_} bowlers; {rd}',f'{a} before {b}, correlation between timings {r:g}: expected share (%)',None,float(v),note=f'{a} {mp} (SD used {s_a:.3f}) against {b} {md} (SD used {s_b:.3f}), timing as % of back-foot impact to release; correlation applied to the SDs used; '+NOTE_I,count=False)
                if r==0:
                    kz=z27[z27.measure.str.startswith(f'{grp_}: {a} before {b} (')&z27.measure.str.contains('between bowlers' if rd.startswith('between') else 'per ball')]
                    assert len(kz)==1 and abs(float(kz.estimate.iloc[0])-v)<1e-9,('block 29 correlation 0 row differs from block 27 section h',grp_,b,rd)
    # =============== j. approach-speed slope in plain units ===============
    SJ='j approach-speed slope in plain units'; Mm=MAIN[('D','main','M1')]
    for term,lab in [('jump_b','between-bowler'),('jump_w','within-bowler')]:
        c=Mm['co'].loc[term]
        r29(SJ,'D','primary model M1 (block 0)',f'{lab} slope of ball speed on approach speed (km/h per m/s)',Mm['n'],float(c.coef),float(c.lo),float(c.hi),float(c.p),f'{Mm["nb"]} bowlers, {Mm["n"]} balls; copied from block 0, not counted again',count=False)
        r29(SJ,'D','primary model M1 (block 0)',f'{lab} slope of ball speed on approach speed (m/s of ball speed per m/s of approach speed; km/h divided by 3.6)',Mm['n'],float(c.coef/3.6),float(c.lo/3.6),float(c.hi/3.6),float(c.p),f'{Mm["nb"]} bowlers, {Mm["n"]} balls; same interval and p as block 0, divided by 3.6; p not counted again',count=False)
    # =============== write ===============
    Z=pd.DataFrame(rows29); Z['n']=Z['n'].astype('Int64'); Z.to_csv(OUT+'/29_Outside_review_checks.csv',index=False)
    # markdown
    fp=lambda v:'' if v is None or v!=v else ('<0.001' if v<0.001 else f'{v:.3f}')
    f3=lambda v:'' if v is None or v!=v else f'{v:.4g}'
    M=['## 29 Checks raised by outside review','','An outside reviewer raised several checks that the data already held can answer. This block computes them; every number comes from this script. Sections a, b, g, h, i and j are computed once (ball level; bowler clusters are scheme D). Sections c, d, e and f are computed for all four bowler schemes; the tables below show scheme D (primary, 44 bowlers of whom 40 have 4 or more balls) and the other schemes are in 29_Outside_review_checks.csv. The p-values computed here are counted in block 22 (exploratory blocks). Hip before arm is the block 17 definition: the letter H comes before the letter A in the suit\'s four-letter order code.','']
    TT=[(SA,'(a) Ceilings in the peak rotation speeds'),(SB,'(b) Order by workshop and closeness to the ceiling'),(SC,'(c) Consistent bowlers by workshop pair'),(SD_,'(d) Consistency with the number of balls equalised'),(SE,'(e) Consistency measures that allow for the number of balls'),(SF,'(f) Chance expectation for bowlers always arm first'),(SG,'(g) Matched against unmatched suit rows'),(SH,'(h) Elbow flexion at its limit'),(SI_,'(i) Expected shares with correlated timings'),(SJ,'(j) Approach-speed slope in plain units')]
    for sec,tt in TT:
        z=Z[Z.section==sec]
        if sec in (SC,SD_,SE,SF): z=z[z.scheme=='D']
        M+=['### '+tt,'']
        if sec==SA:
            M+=['Rule for the ceiling flag: '+CEIL_RULE+'. Peak rotation speeds are in the suit\'s units (deg/s).','']
            M+=['| Set, segment and workshop | n | Min | Median | 95th | 99th | Max | Median / max | Share within 2% of max | Balls exactly at max | Distinct values in top 5% (balls) | Visible ceiling |','|---|---|---|---|---|---|---|---|---|---|---|---|']
            for gp,zz in z[z.group.str.contains(' peak, ')].groupby('group',sort=False):
                g=lambda k:float(zz[zz.measure.str.startswith(k)].estimate.iloc[0])
                M.append(f'| {gp} | {int(zz.n.iloc[0])} | {g("minimum"):.0f} | {g("median"):.0f} | {g("95th"):.0f} | {g("99th"):.0f} | {g("maximum"):.0f} | {g("median as"):.3f} | {g("share of balls within 2%"):.3f} | {g("number of balls exactly"):.0f} | {g("number of distinct"):.0f} ({g("number of balls in the top"):.0f}) | {"yes" if g("visible ceiling")==1 else "no"} |')
            M+=['','| Ratio or reference | Value | Note |','|---|---|---|']
            for r in z[~z.group.str.contains(' peak, ')].itertuples(): M.append(f'| {r.group}: {r.measure} | {r.estimate:.4f} | {r.note} |')
            M+=['']
        elif sec==SH:
            M+=['| Group | Measure | n | Value | Note |','|---|---|---|---|---|']+[f'| {r.group} | {r.measure} | {"" if pd.isna(r.n) else int(r.n)} | {f3(r.estimate)} | {r.note} |' for r in z.itertuples()]+['']
        elif sec==SI_:
            M+=['| Source and reading | Pair and correlation | Expected share (%) | Note |','|---|---|---|---|']+[f'| {r.group} | {r.measure} | {r.estimate:.2f} | {r.note} |' for r in z.itertuples()]+['']
        else:
            M+=['| Scheme | Group | Measure | n | Estimate | 95% interval | p | Note |','|---|---|---|---|---|---|---|---|']
            for r in z.itertuples(): M.append(f'| {r.scheme} | {r.group} | {r.measure} | {"" if pd.isna(r.n) else int(r.n)} | {f3(r.estimate)} | {"" if r.lo!=r.lo else f3(r.lo)+" to "+f3(r.hi)} | {fp(r.p)} | {r.note} |')
            M+=['']
    print('BLOCK29 rows',len(Z),'p-values counted',PC.get((B29,CAT29),0))
    return M
B29_MD=block29()

# ================= BLOCK 30: results by export version (added 28 Nov 2026) =================
# Why: the forensic scan (forensic scan of the export files) found two export versions of the suit data.
# Earlier version = Raipur and Delhi: two fields absent, arm peak rotation speed lower by about the square root of 3 (maxima 1,822 against 3,155 deg/s), lower caps on some arm-position fields at Raipur, front-knee readings below 3.
# Later version = Bengaluru and Ludhiana.
# This block only reads existing objects (d, SCH, BT, MAIN, the helpers of blocks 0, 17, 19, 20 and 27) and changes none of them. Its random numbers come only from its own seeded generators (_bseed labels that begin with 30, and the block 27 seeds where a block 27 figure is repeated).
# Writes 30_Export_version.csv (long format: section, scheme, version, measure, n, estimate, lo, hi, p, note) and a markdown section.
# Every p-value this block computes (sections c, d, e and f) is counted in block 22, category exploratory blocks. Sections a, b and g carry no p-values.
# Privacy: the four workshops are named only by city through the map below. Other groups are not named. No group, session, folder, person or name value is printed or written.
def block30():
    from scipy import stats as _st
    B30='30 Results by export version'; CAT30='exploratory blocks'; NB30=5000; NC30=2000
    CITY={'RAI001':'Raipur','DEL002':'Delhi','BLR001':'Bengaluru','LDH001':'Ludhiana'}
    VERS={'RAI001':'earlier','DEL002':'earlier','BLR001':'later','LDH001':'later'}
    EW=['RAI001','DEL002']; LW=['BLR001','LDH001']; SQ3=float(np.sqrt(3)); NAN=float('nan')
    CITIES=['Raipur','Delhi','Bengaluru','Ludhiana']
    rows30=[]
    def r30(sec,sc,ver,meas,n=None,est=NAN,lo=NAN,hi=NAN,p=NAN,note='',count=True):
        rows30.append(dict(section=sec,scheme=sc,version=ver,measure=meas,n=n,estimate=est,lo=lo,hi=hi,p=p,note=note))
        if count and p is not None and p==p: _pc(B30,CAT30)
    SEGN=[('hip','SEQ_peak1'),('back','SEQ_peak2'),('shoulder','SEQ_peak3'),('arm','SEQ_peak4')]
    SCL=['D','A','B','C']
    # ---------------- frames ----------------
    A=d.copy(); assert A.ws.isin(list(CITY)).all()
    A['city']=A.ws.map(CITY); A['ver']=A.ws.map(VERS)
    for nm,c in SEGN: A[nm]=pd.to_numeric(A[c],errors='coerce')
    A['la']=pd.to_numeric(A['General.MaxLeadingArmRotationSpeed'],errors='coerce'); A['ft']=pd.to_numeric(A['General.MaxFrontThighSpeed'],errors='coerce')
    A['kneeang']=pd.to_numeric(A['FrontFootContact.FrontFootKneeAngle'],errors='coerce'); A['spd']=A.speed_kmph; A['jmp']=A['Jump.StrideSpeed']/100
    raw=load_raw()[0]; g_=raw['group'].astype(str)
    R4=raw[g_.isin(WS4).values].copy()
    R4['ws']=R4['group'].astype(str)
    assert R4.ws.isin(list(CITY)).all()
    R4['city']=R4.ws.map(CITY); R4['ver']=R4.ws.map(VERS)
    def _parse(v):
        try: return [float(a) for a in ast.literal_eval(str(v)) if a is not None]
        except Exception: return []
    ks=R4['General.KinematicSequenceSpeeds'].apply(_parse)
    for i,(nm,_c) in enumerate(SEGN): R4[nm]=ks.apply(lambda v,i=i:v[i] if len(v)>i else np.nan)
    R4['la']=pd.to_numeric(R4['General.MaxLeadingArmRotationSpeed'],errors='coerce'); R4['ft']=pd.to_numeric(R4['General.MaxFrontThighSpeed'],errors='coerce')
    R4['kneeang']=pd.to_numeric(R4['FrontFootContact.FrontFootKneeAngle'],errors='coerce'); R4['spd']=R4.speed_kmph; R4['jmp']=pd.to_numeric(R4['Jump.StrideSpeed'],errors='coerce')/100
    assert len(R4)==Y21.loc[Y21.group.isin(list(CITY)),'suit_ball_rows'].sum(),'block 30: four-workshop row count differs from block 21'
    # ---------------- helpers copied from block 27 (same arithmetic, so the pooled figures reproduce) ----------------
    def pcorr_batch(w,G,y,x,cs):
        Bn,n=y.shape; cols=[np.ones((Bn,n))]+[(w==g).astype(float) for g in range(1,G)]+cs
        X=np.stack(cols,axis=2); Pi=np.linalg.pinv(X,rcond=1e-10)
        def res(v): return v-np.einsum('bnk,bk->bn',X,np.einsum('bkn,bn->bk',Pi,v))
        ra,rb=res(y),res(x); sa=np.sqrt((ra**2).sum(1)); sb=np.sqrt((rb**2).sum(1)); ok=(sa>1e-9)&(sb>1e-9)
        return np.where(ok,(ra*rb).sum(1)/np.where(ok,sa*sb,1.0),np.nan)
    def partial27(b,ctrls,seed):
        b=b.dropna(subset=['sp','C1']+ctrls); n=len(b); w=pd.factorize(b.ws,sort=True)[0]; G=int(w.max())+1
        Y=b.sp.values; Xv=b.C1.values; C=[b[c].values.astype(float) for c in ctrls]
        def run(ix): return pcorr_batch(w[ix],G,_rankdata(Y[ix],axis=1),_rankdata(Xv[ix],axis=1),[_rankdata(c[ix],axis=1) for c in C])
        r=float(run(np.arange(n)[None,:])[0]); k=(G-1)+len(C); df=n-2-k
        p=float(2*_st.t.sf(abs(r*np.sqrt(df/(1-r*r))),df))
        bs=run(np.random.default_rng(seed).integers(0,n,(NB30,n)))
        return r,p,df,k,float(np.nanpercentile(bs,2.5)),float(np.nanpercentile(bs,97.5)),int(np.isnan(bs).sum()),n
    def corr27(x,y,ws,seed):
        x=np.asarray(x,float); y=np.asarray(y,float); ws=np.asarray(ws); ok=~(np.isnan(x)|np.isnan(y)); x,y,ws=x[ok],y[ok],ws[ok]; n=len(x)
        if n<5: return None
        w=pd.factorize(ws,sort=True)[0]; bc=_boot_corr(x,y,w,NB30,seed); xc,yc=_cen_a(x,w),_cen_a(y,w); rc=_st.spearmanr(xc,yc)
        return dict(n=n,est=float(rc[0]),lo=bc['Spearman centred'][0],hi=bc['Spearman centred'][1],p=float(rc[1]))
    def ballframe(s_):
        fr,col=SCH[s_]; t=fr.copy(); o=t['General.KinematicSequenceOrder'].astype(str)
        t['hba']=(o.str.find('H')<o.str.find('A')).astype(float)
        t['pkH']=pd.to_numeric(t['SEQ_peak1'],errors='coerce'); t['pkA']=pd.to_numeric(t['SEQ_peak4'],errors='coerce')
        return t.sort_values(['session_id','idx'],kind='mergesort'),col
    def bowlers(t,col):
        g=t.groupby(col)
        b=pd.DataFrame(dict(ws=g.ws.first(),n=g.size(),k=g.hba.sum(),sp=g.sp.mean(),jump=g.jump.mean(),runup=g.runup.mean(),medH=g.pkH.median(),medA=g.pkA.median()))
        b=b[b.n>=4].copy(); b['E']=b.k/b.n; b['C1']=np.maximum(b.k,b.n-b.k)/b.n
        b['grp']=np.where(b.E>=1-1e-12,'always hip first',np.where(b.E<=1e-12,'always arm first','changes'))
        return b
    BF={s_:ballframe(s_) for s_ in SCL}; BW={s_:bowlers(*BF[s_]) for s_ in SCL}
    # ---------------- reproduction checks against blocks 17 and 27 (pooled, uncorrected) ----------------
    Z27=pd.read_csv(OUT+'/27_Review_checks.csv')
    _bd=BW['D']
    _r=partial27(_bd,['n','jump'],_bseed('27a|(ii) |D')); _ref=Z27[(Z27.scheme=='D')&Z27.section.str.startswith('a ')&Z27.measure.str.endswith('(ii) workshop, number of balls and jump-stride approach speed')].iloc[0]
    assert abs(_r[0]-_ref.estimate)<1e-9 and abs(_r[4]-_ref.lo)<1e-9 and abs(_r[5]-_ref.hi)<1e-9,'block 30 does not reproduce block 27 (a)(ii)'
    _r=partial27(_bd,['n','jump','medH','medA'],_bseed('27a|(iv) |D')); _ref=Z27[(Z27.scheme=='D')&Z27.section.str.startswith('a ')&Z27.measure.str.endswith('hip peak size and arm peak size (bowler medians)')].iloc[0]
    assert abs(_r[0]-_ref.estimate)<1e-9 and abs(_r[4]-_ref.lo)<1e-9,'block 30 does not reproduce block 27 (a)(iv)'
    _c=corr27(_bd.medA,_bd.C1,_bd.ws,_bseed('27c|medA|all bowlers|D')); _ref=Z27[(Z27.scheme=='D')&Z27.measure.str.startswith('Spearman rho of C1 with bowler median arm peak size, all bowlers')].iloc[0]
    assert abs(_c['est']-_ref.estimate)<1e-9 and abs(_c['lo']-_ref.lo)<1e-9,'block 30 does not reproduce block 27 (c) arm'
    _g27=_bd.grp.value_counts()
    assert (int(_g27.get('always hip first',0)),int(_g27.get('always arm first',0)),int(_g27.get('changes',0)))==(13,3,24),'block 30: pooled bowler groups differ from the paper'
    # =============== a. what differs ===============
    def describe(F,sec):
        GR=[('earlier',F[F.ver=='earlier']),('later',F[F.ver=='later'])]+[(c,F[F.city==c]) for c in CITIES]
        for lab,G in GR:
            n=len(G); vn=('earlier version' if lab in ('earlier','Raipur','Delhi') else 'later version')
            r30(sec,'all',lab,'number of balls',n,float(n),note=vn,count=False)
            for fld,col in [('leading-arm rotation speed field (MaxLeadingArmRotationSpeed)','la'),('front-thigh speed field (MaxFrontThighSpeed)','ft')]:
                k=int(G[col].notna().sum()); r30(sec,'all',lab,'share of balls with the '+fld+' present',n,k/n if n else NAN,note=f'{k} of {n} balls',count=False)
            for nm,_c in SEGN:
                v=G[nm].dropna().values
                if len(v)==0: continue
                q1,md,q3=np.percentile(v,[25,50,75])
                r30(sec,'all',lab,f'{nm} peak rotation speed, median (lo and hi are the 25th and 75th percentiles; deg/s)',len(v),float(md),float(q1),float(q3),note=f'interquartile range {q3-q1:.1f}',count=False)
                r30(sec,'all',lab,f'{nm} peak rotation speed, maximum (deg/s)',len(v),float(v.max()),count=False)
            P4=G[[nm for nm,_ in SEGN]].dropna().values
            if len(P4): r30(sec,'all',lab,'share of balls on which the arm peak is the largest of the four (strictly)',len(P4),float((P4[:,3]>P4[:,:3].max(1)).mean()),note=f'{int((P4[:,3]==P4[:,:3].max(1)).sum())} balls tie for largest',count=False)
            kn=G.kneeang.dropna()
            if len(kn):
                r30(sec,'all',lab,'front-knee angle at front-foot contact, minimum (degrees)',len(kn),float(kn.min()),count=False)
                r30(sec,'all',lab,'share of balls with front-knee angle at 2 degrees or below',len(kn),float((kn<=2).mean()),note=f'{int((kn<=2).sum())} of {len(kn)} balls',count=False)
                r30(sec,'all',lab,'front-knee angle at front-foot contact, median (degrees)',len(kn),float(kn.median()),count=False)
            sp_=G.spd.dropna(); jm_=G.jmp.dropna()
            if len(sp_): r30(sec,'all',lab,'ball speed, median (km/h)',len(sp_),float(sp_.median()),note='balls with an app speed only',count=False)
            if len(jm_): r30(sec,'all',lab,'jump-stride approach speed, median (m/s)',len(jm_),float(jm_.median()),note='Jump.StrideSpeed divided by 100',count=False)
        E=F[F.ver=='earlier']; L=F[F.ver=='later']
        for nm,_c in SEGN:
            ve=E[nm].dropna().values; vl=L[nm].dropna().values
            for qn,ql in [(50,'median'),(75,'75th percentile'),(95,'95th percentile'),(99,'99th percentile'),(100,'maximum')]:
                a_=float(np.percentile(ve,qn)); b_=float(np.percentile(vl,qn))
                r30(sec,'all','later over earlier',f'{nm} peak rotation speed, ratio of later to earlier, {ql}',len(ve)+len(vl),b_/a_,note=f'later {b_:.1f}, earlier {a_:.1f}; square root of 3 is {SQ3:.4f}',count=False)
        r30(sec,'all','constant','square root of 3',None,SQ3,note='the ratio the scan found between the arm maxima 3,155 and 1,822',count=False)
    SAa='a what differs (280 analysis balls)'; SAb='a what differs (all suit rows from the four workshops)'
    describe(A,SAa); describe(R4,SAb)
    # =============== b. descriptive statements by version ===============
    SB='b the paper\'s descriptive statements by version (analysis balls)'
    def flagsB(df):
        o=df['General.KinematicSequenceOrder'].astype(str)
        return pd.DataFrame({'hip before back':(o.str.find('H')<o.str.find('B')).astype(float),'back before arm':(o.str.find('B')<o.str.find('A')).astype(float),'hip before arm':(o.str.find('H')<o.str.find('A')).astype(float)},index=df.index)
    FB=pd.concat([A,flagsB(A)],axis=1); PAIRB=['hip before back','back before arm','hip before arm']
    for lab,G in [('later',FB[FB.ver=='later']),('earlier',FB[FB.ver=='earlier']),('pooled',FB)]:
        n=len(G); r30(SB,'all',lab,'analysis balls',n,float(n),note=f'{G.session_id.nunique()} capture sessions',count=False)
        for nm,_c in SEGN: r30(SB,'all',lab,f'{nm} peak rotation speed, median (deg/s)',n,float(G[nm].median()),count=False)
        P4=G[[nm for nm,_ in SEGN]].values; r30(SB,'all',lab,'share of balls on which the arm peak is the largest of the four (strictly)',n,float((P4[:,3]>P4[:,:3].max(1)).mean()),count=False)
        gg=G.groupby('session_id'); cnt=gg[PAIRB].sum().values; nn=gg.size().values; k=len(nn)
        ix=np.random.default_rng(_bseed('30b|'+lab)).integers(0,k,(NC30,k)); s=cnt[ix].sum(1)/nn[ix].sum(1)[:,None]; lo,hi=np.percentile(s,[2.5,97.5],axis=0)
        for j,pn in enumerate(PAIRB): r30(SB,'all',lab,f'share of balls with {pn}',n,float(G[pn].mean()),float(lo[j]),float(hi[j]),note=f'95% interval: bootstrap over {k} capture sessions, {NC30} draws, seed {_bseed("30b|"+lab)}',count=False)
        if lab=='pooled':
            z17=pd.read_csv(OUT+'/17_Sequence.csv'); v17=float(pd.to_numeric(z17[(z17.set=='S1')&(z17.metric=='share hip before arm')].value).iloc[0]); assert abs(v17-float(G['hip before arm'].mean()))<1e-12,'block 30 pooled hip before arm differs from block 17'
    for lab,sub in [('later',LW),('earlier',EW),('pooled',LW+EW)]:
        b=BW['D'][BW['D'].ws.isin(sub)]; vc=b.grp.value_counts()
        for gl in ['always hip first','always arm first','changes']:
            r30(SB,'D',lab,f'bowlers {gl} (hip before arm; bowlers with 4 or more balls)',len(b),float(vc.get(gl,0)),note='counts of bowlers; block 27 definition; each bowler belongs to one workshop and so to one version',count=False)
    # =============== c. main results within each version ===============
    SC='c the paper\'s main results within each version'
    VSUB={'later':LW,'earlier':EW}
    def heldout(b_,sc,ver):
        b_=b_.dropna(subset=['sp','jump','runup','knee','trunk']); y=b_.sp.values; n=len(y)
        if n<6: r30(SC,sc,ver,'held-out error',n,note='fewer than 6 bowlers',count=False); return
        one=np.ones((n,1)); WD=pd.get_dummies(b_.ws,drop_first=True).astype(float).values
        gm=_loo_np(y,one); sse_gm=((y-gm)**2).sum()
        for lab,X in [('workshop alone',np.hstack([one,WD])),('workshop plus jump-stride approach speed',np.hstack([one,b_.jump.values[:,None],WD]))]:
            pr=_loo_np(y,X); sse=((y-pr)**2).sum()
            r30(SC,sc,ver,f'held-out mean absolute error, {lab} (km/h, leave one bowler out)',n,float(np.abs(y-pr).mean()),note='bowler level, block 20 convention',count=False)
            r30(SC,sc,ver,f'held-out R2 against the leave-one-out grand mean, {lab}',n,float(1-sse/sse_gm),note='bowler level, block 20 convention',count=False)
        r30(SC,sc,ver,'held-out mean absolute error, grand mean only (km/h)',n,float(np.abs(y-gm).mean()),note='bowler level',count=False)
    for sc in SCL:
        fr,col=SCH[sc]
        for ver in ['later','earlier']:
            x=fr[fr.ws.isin(VSUB[ver])].copy(); nbow=x[col].nunique()
            r30(SC,sc,ver,'balls and bowlers',len(x),float(nbow),note=f'estimate = number of bowlers; {len(x)} balls',count=False)
            b=BW[sc][BW[sc].ws.isin(VSUB[ver])]
            r30(SC,sc,ver,'bowlers with 4 or more balls (used for consistency of order)',len(b),float(len(b)),note=f'{int(b.n.sum())} balls',count=False)
            bt=BT[sc][BT[sc].ws.isin(VSUB[ver])]
            c_=corr27(bt.jump,bt.sp,bt.ws,_bseed(f'30c|approach|{sc}|{ver}'))
            if c_ is None: r30(SC,sc,ver,'jump-stride approach speed against ball speed, Spearman, workshop means removed',len(bt),note='fewer than 5 bowlers')
            else: r30(SC,sc,ver,'jump-stride approach speed against ball speed, Spearman, workshop means removed',c_['n'],c_['est'],c_['lo'],c_['hi'],c_['p'],note=f'bowler level; 95% interval: bootstrap over bowlers, {NB30} draws, seed {_bseed(f"30c|approach|{sc}|{ver}")}')
            okfit=False
            try:
                rr=_fit(F1,_prep(x,col),C1); okfit=bool(rr['conv'])
                nt=f'{rr["note"]}; {rr["nb"]} bowlers, {rr["n"]} balls'+('' if okfit else '; DID NOT CONVERGE (converged flag false)')+(f'; fit warnings: {rr["nw"]}' if rr['nw'] else '')+f'; bowler intercept SD {rr["sdi"]:.2f}, residual SD {rr["sdr"]:.2f}'
                for term,lab in [('jump_b','between-bowler approach speed (km/h per m/s)'),('jump_w','within-bowler approach speed (km/h per m/s)'),('knee_b','between-bowler front-knee angle (km/h per degree)'),('knee_w','within-bowler front-knee angle (km/h per degree)'),('trunk_b','between-bowler trunk flexion (km/h per degree)'),('trunk_w','within-bowler trunk flexion (km/h per degree)')]:
                    cc=rr['co'].loc[term]; r30(SC,sc,ver,'primary mixed model refitted on this version alone, '+lab,rr['n'],float(cc.coef),float(cc.lo),float(cc.hi),float(cc.p),note=nt)
            except Exception as e:
                r30(SC,sc,ver,'primary mixed model refitted on this version alone',len(x),note='FIT FAILED ('+type(e).__name__+')',count=False)
            if not okfit:
                bt2=btab(x,col); m=smf.ols('sp~jump+knee+trunk+C(ws)',bt2).fit(); ci=m.conf_int()
                for term,lab in [('jump','approach speed (km/h per m/s)'),('knee','front-knee angle (km/h per degree)'),('trunk','trunk flexion (km/h per degree)')]:
                    r30(SC,sc,ver,'bowler-level regression in place of the mixed model, '+lab,int(m.nobs),float(m.params[term]),float(ci.loc[term,0]),float(ci.loc[term,1]),float(m.pvalues[term]),note='ordinary least squares on bowler means with workshop; used because the mixed model did not converge on this version')
            heldout(BT[sc][BT[sc].ws.isin(VSUB[ver])],sc,ver)
            if len(b)>=5:
                c1=corr27(b.C1,b.sp,b.ws,_bseed(f'30c|C1|{sc}|{ver}'))
                r30(SC,sc,ver,'consistency of order (C1) against ball speed, Spearman, workshop means removed',c1['n'],c1['est'],c1['lo'],c1['hi'],c1['p'],note=f'bowlers with 4 or more balls; 95% interval: bootstrap over bowlers, {NB30} draws, seed {_bseed(f"30c|C1|{sc}|{ver}")}')
            else: r30(SC,sc,ver,'consistency of order (C1) against ball speed',len(b),note='fewer than 5 bowlers',count=False)
            if len(b)>=8:
                sd_=_bseed(f'30c|partial|{sc}|{ver}'); r,p,df_,k,lo,hi,nu,n=partial27(b,['n','jump'],sd_)
                r30(SC,sc,ver,'consistency of order (C1) against ball speed with workshop, number of balls and jump-stride approach speed held fixed (partial Spearman)',n,r,lo,hi,p,note=f'ranks residualised on workshop dummies, rank of number of balls and rank of bowler mean jump-stride speed; df = {df_}; 95% interval: bootstrap over bowlers, {NB30} draws, seed {sd_}'+(f'; {nu} draws undefined' if nu else ''))
            else: r30(SC,sc,ver,'consistency of order (C1) with number of balls and approach speed held fixed',len(b),note='fewer than 8 bowlers',count=False)
    # =============== d. do the relations differ between versions ===============
    SD='d do the main relations differ between versions (scheme D)'
    xD=SCH['D'][0].copy(); xD['later']=xD.ws.isin(LW).astype(float)
    for term,lab in [('jump_b','between-bowler approach speed'),('knee_b','front-knee angle (between-bowler)')]:
        f_=F1+f' + {term}:later'
        try:
            rr=_fit(f_,_prep(xD,'person_D'),C1+['later'])
            nt=f'{rr["note"]}; {rr["nb"]} bowlers, {rr["n"]} balls; workshop effects absorb the version level, so only the slope difference is estimated'+('' if rr['conv'] else '; DID NOT CONVERGE')
            ci=rr['co'].loc[term+':later']; r30(SD,'D','later minus earlier',f'primary mixed model, {lab} slope, interaction with later version (km/h per unit)',rr['n'],float(ci.coef),float(ci.lo),float(ci.hi),float(ci.p),note=nt)
            cb=rr['co'].loc[term]; r30(SD,'D','earlier',f'primary mixed model, {lab} slope in the earlier version (reference term of the interaction model; km/h per unit)',rr['n'],float(cb.coef),float(cb.lo),float(cb.hi),float(cb.p),note=nt)
        except Exception as e: r30(SD,'D','later minus earlier',f'primary mixed model, {lab} interaction',None,note='FIT FAILED ('+type(e).__name__+')',count=False)
    bD=BT['D'].copy(); bD['later']=bD.ws.isin(LW).astype(float)
    for lab,f_,term in [('approach speed','sp~jump+jump:later+C(ws)','jump:later'),('front-knee angle','sp~jump+knee+trunk+C(ws)+knee:later','knee:later')]:
        m=smf.ols(f_,bD).fit(); ci=m.conf_int().loc[term]
        r30(SD,'D','later minus earlier',f'bowler-level regression of ball speed ({f_.split("~")[1]}), {lab} slope, interaction with later version',int(m.nobs),float(m.params[term]),float(ci[0]),float(ci[1]),float(m.pvalues[term]),note='ordinary least squares on bowler means; workshop effects absorb the version level')
    def boot_draws(x,y,w,B,seed):
        n=len(x); ix=np.random.default_rng(seed).integers(0,n,(B,n)); X=x[ix]; Y=y[ix]; Wd=w[ix]
        def cen(V):
            out=V.copy()
            for g in np.unique(w):
                m=(Wd==g); c=m.sum(1); s_=(V*m).sum(1); mu=np.divide(s_,c,out=np.zeros(B),where=c>0); out=out-np.where(m,mu[:,None],0.0)
            return out
        Xc,Yc=cen(X),cen(Y); Ar=_rankdata(Xc,axis=1); Br=_rankdata(Yc,axis=1); Ar=Ar-Ar.mean(1,keepdims=True); Br=Br-Br.mean(1,keepdims=True)
        den=np.sqrt((Ar*Ar).sum(1)*(Br*Br).sum(1)); return np.divide((Ar*Br).sum(1),den,out=np.full(B,np.nan),where=den>0)
    est={}; dr={}
    for ver in ['later','earlier']:
        b=BW['D'][BW['D'].ws.isin(VSUB[ver])]; w=pd.factorize(b.ws,sort=True)[0]
        est[ver]=_st.spearmanr(_cen_a(b.C1.values,w),_cen_a(b.sp.values,w))[0]; dr[ver]=boot_draws(b.C1.values.astype(float),b.sp.values.astype(float),w,NB30,_bseed(f'30d|C1|{ver}'))
    dd_=dr['later']-dr['earlier']; dd_=dd_[~np.isnan(dd_)]; dif=float(est['later']-est['earlier'])
    pb=float(min(1.0,2*(min(int((dd_<=0).sum()),int((dd_>=0).sum()))+1)/(len(dd_)+1)))
    r30(SD,'D','later minus earlier','consistency of order (C1) against ball speed, difference in Spearman correlation (workshop means removed)',int(len(BW['D'])),dif,float(np.percentile(dd_,2.5)),float(np.percentile(dd_,97.5)),pb,note=f'later {est["later"]:.3f}, earlier {est["earlier"]:.3f}; bowlers resampled separately within each version, {NB30} draws each, seeds {_bseed("30d|C1|later")} and {_bseed("30d|C1|earlier")}; p is the two-sided bootstrap p, 2 x (smaller tail count + 1) / (draws + 1)')
    # =============== e. peak sizes on one scale ===============
    SE='e peak sizes with the arm reading put on one scale (scheme D)'
    t0,col0=BF['D']
    def variant(kind):
        t=t0.copy()
        for nm,c in SEGN: t['v_'+nm]=pd.to_numeric(t[c],errors='coerce')
        if kind=='i': m=t.ws.isin(EW).values; t.loc[m,'v_arm']=t.loc[m,'v_arm']*SQ3
        if kind=='ii':
            for nm,_c in SEGN: t['v_'+nm]=t.groupby('ws')['v_'+nm].transform(lambda v:pd.Series((_rankdata(v.values)-0.5)/len(v),index=v.index))
        t['pkH']=t['v_hip']; t['pkA']=t['v_arm']; return t
    VAR=[('uncorrected',None),('(i) arm reading multiplied by the square root of 3 in the earlier version','i'),('(ii) every peak size converted to its percentile rank within workshop, (rank - 0.5) / balls','ii')]
    UNC={}
    for vlab,kind in VAR:
        t=variant(kind); bt=t.groupby(col0).agg(ws=('ws','first'),sp=('sp','mean'),**{nm:('v_'+nm,'mean') for nm,_ in SEGN})
        for nm,_c in SEGN:
            c_=corr27(bt[nm],bt.sp,bt.ws,_bseed('30e1|'+nm)); key=('e1',nm)
            if kind is None:
                UNC[key]=c_['est']; z17=pd.read_csv(OUT+'/17_Sequence.csv'); L17={'hip':'H','back':'B','shoulder':'S','arm':'A'}[nm]
                v17=float(pd.to_numeric(z17[(z17.set=='S1 bowler level (scheme D)')&(z17.metric==L17+' peak (bowler mean): Spearman rho with ball speed (workshop-centred)')].value).iloc[0]); assert abs(v17-c_['est'])<1e-9,'block 30 does not reproduce block 17 section d'
                cmp_='reproduces the block 17 section d figure'
            else: cmp_=f'uncorrected {UNC[key]:.3f}; change {c_["est"]-UNC[key]:+.3f}'+('; this peak is unchanged by the correction' if (kind=='i' and nm!='arm') else '')
            r30(SE,'D',vlab,f'{nm} peak size (bowler mean) against ball speed across bowlers, Spearman, workshop means removed',c_['n'],c_['est'],c_['lo'],c_['hi'],c_['p'],note=f'{cmp_}; 95% interval: bootstrap over bowlers, {NB30} draws, seed {_bseed("30e1|"+nm)}')
        b=bowlers(t,col0)
        for col_,nm in [('medA','arm'),('medH','hip')]:
            c_=corr27(b[col_],b.C1,b.ws,_bseed(f'27c|{col_}|all bowlers|D')); key=('e2',nm)
            if kind is None: UNC[key]=c_['est']; cmp_='reproduces the block 27 section c figure'
            else: cmp_=f'uncorrected {UNC[key]:.3f}; change {c_["est"]-UNC[key]:+.3f}'+('; this peak is unchanged by the correction' if (kind=='i' and nm!='arm') else '')
            r30(SE,'D',vlab,f'consistency of order (C1) against bowler median {nm} peak size, Spearman, workshop means removed',c_['n'],c_['est'],c_['lo'],c_['hi'],c_['p'],note=f'{cmp_}; bowlers with 4 or more balls; 95% interval: bootstrap over bowlers, {NB30} draws, seed {_bseed(f"27c|{col_}|all bowlers|D")} (the block 27 seed)')
        r,p,df_,k,lo,hi,nu,n=partial27(b,['n','jump','medH','medA'],_bseed('27a|(iv) |D')); key=('e3','x')
        if kind is None: UNC[key]=r; cmp_='reproduces the block 27 section a (iv) figure'
        else: cmp_=f'uncorrected {UNC[key]:.3f}; change {r-UNC[key]:+.3f}'
        r30(SE,'D',vlab,'consistency of order (C1) against ball speed with workshop, number of balls, jump-stride approach speed, hip peak size and arm peak size held fixed (partial Spearman)',n,r,lo,hi,p,note=f'{cmp_}; df = {df_}; 95% interval: bootstrap over bowlers, {NB30} draws, seed {_bseed("27a|(iv) |D")} (the block 27 seed)')
    # =============== f. front knee with readings at 2 degrees or below removed ===============
    SF='f front-knee term with readings at 2 degrees or below removed'
    for sc in SCL:
        fr,col=SCH[sc]; keep=~(pd.to_numeric(fr['FrontFootContact.FrontFootKneeAngle'],errors='coerce')<=2); x=fr[keep.values].copy()
        nrem=int((~keep).sum()); lost=len(set(fr[col].dropna())-set(x[col].dropna()))
        rem_by={c:int(((~keep)&(fr.ws==w)).sum()) for w,c in CITY.items()}
        try:
            rr=_fit(F1,_prep(x,col),C1); base=MAIN[(sc,'main','M1')]['co']
            nt=f'{nrem} balls removed ({", ".join(f"{c} {rem_by[c]}" for c in CITIES)}), {lost} bowlers lost; {rr["note"]}; {rr["nb"]} bowlers, {rr["n"]} balls'+('' if rr['conv'] else '; DID NOT CONVERGE')
            for term,lab in [('knee_b','between-bowler front-knee angle (km/h per degree)'),('knee_w','within-bowler front-knee angle (km/h per degree)')]:
                cc=rr['co'].loc[term]; r30(SF,sc,'all',f'primary mixed model, {lab}, readings at 2 degrees or below removed',rr['n'],float(cc.coef),float(cc.lo),float(cc.hi),float(cc.p),note=f'with all balls (block 0): {base.loc[term,"coef"]:.3f}, interval {base.loc[term,"lo"]:.3f} to {base.loc[term,"hi"]:.3f}, p {base.loc[term,"p"]:.3g}; '+nt)
        except Exception as e: r30(SF,sc,'all','primary mixed model with readings at 2 degrees or below removed',len(x),note='FIT FAILED ('+type(e).__name__+')',count=False)
    # =============== g. method-section constants and counts ===============
    SG='g method-section facts'
    for cty in CITIES:
        w=[k for k,v in CITY.items() if v==cty][0]
        r30(SG,'all',VERS[w],f'workshop {cty}: capture dates',int((A.ws==w).sum()),note='capture dates are not given in the public release; n is the number of analysis balls',count=False)
    for ver,sub in [('earlier',EW),('later',LW)]:
        r30(SG,'all',ver,'analysis balls',int(A.ws.isin(sub).sum()),float(A.ws.isin(sub).sum()),note=', '.join(f'{CITY[w]} {int((A.ws==w).sum())}' for w in sub),count=False)
        for sc in SCL:
            fr,col=SCH[sc]; x=fr[fr.ws.isin(sub)]
            r30(SG,sc,ver,'bowlers',len(x),float(x[col].nunique()),note=f'{len(x)} balls',count=False)
    # =============== write ===============
    Z=pd.DataFrame(rows30); Z['n']=Z['n'].astype('Int64'); Z.to_csv(OUT+'/30_Export_version.csv',index=False)
    fv=lambda v:'' if v is None or v!=v else f'{v:.4g}'
    fp=lambda v:'' if v is None or v!=v else ('<0.001' if v<0.001 else f'{v:.3f}')
    M=['## 30 Results by export version','','The forensic scan of the suit data (forensic scan of the export files) found two export versions. Earlier version: Raipur and Delhi; two fields are absent, the arm peak rotation speed is about 1.73 times lower, some arm-position fields are capped lower at Raipur, and the front-knee angle has readings below 3. Later version: Bengaluru and Ludhiana. This block shows how the results stand when the version is taken into account. It changes no other block. Sections: a what differs, b descriptive statements by version, c main results within each version, d tests of whether the relations differ, e peak sizes on one scale, f front knee with the low readings removed, g method facts. Long-format rows with n, intervals and notes are in 30_Export_version.csv. Intervals are 95%. Bootstrap draws resample bowlers (5000 draws) or capture sessions (2000 draws) with fixed seeds. The p-values computed here are counted in block 22.','']
    for sec in Z.section.unique():
        z=Z[Z.section==sec]; M+=['### '+sec,'','| Scheme | Version | Measure | n | Estimate | 95% interval or quartiles | p | Note |','|---|---|---|---|---|---|---|---|']
        for r in z.itertuples():
            ci=(fv(r.lo)+' to '+fv(r.hi)) if (r.lo==r.lo and r.hi==r.hi) else ''
            M.append(f'| {r.scheme} | {r.version} | {r.measure} | {"" if pd.isna(r.n) else int(r.n)} | {fv(r.estimate)} | {ci} | {fp(r.p)} | {r.note} |')
        M.append('')
    print('BLOCK30 rows',len(Z),'p-values counted',PC.get((B30,CAT30),0),'analysis balls earlier/later',int(A.ws.isin(EW).sum()),int(A.ws.isin(LW).sum()))
    return M
B30_MD=block30()

# ---- block 22: test count (automatic, from the tables each block produced) ----
CAT=['main-model terms','planned bowler-level tests','screens with false-discovery correction','sensitivity variants','exploratory blocks']
def _isnum(v): return isinstance(v,(float,int,np.floating,np.integer)) and not isinstance(v,bool) and v==v
_pkey=lambda k: bool(re.search(r'(^p )|( p )|( p$)|: p|p beyond|OLS p',k)) or k=='p'
def count22():
    T={}
    def add(b,c,k): 
        if k: T[(b,c)]=T.get((b,c),0)+int(k)
    for r_ in MAINROWS:
        if _isnum(r_[7]): add('0 Main model','main-model terms' if r_[1]=='main' else 'sensitivity variants',1)
    for blk,mets in R.items():
        for k,v in mets.items():
            if not _pkey(k): continue
            n_=sum(1 for x_ in v.values() if _isnum(x_))
            if blk.startswith('2 '): c_='planned bowler-level tests' if re.match(r'^(p |OLS p )(runup|jump|knee|trunk|armpos|arm)$',k) else 'sensitivity variants'
            elif blk[:2] in ('12','13'): c_='sensitivity variants'
            else: c_='exploratory blocks'
            add(blk,c_,n_)
    add('5 Full screen','screens with false-discovery correction',int(pd.concat(TABLES['full_screen']).p.notna().sum()))
    add('6 Residual screen','screens with false-discovery correction',int(pd.concat(TABLES['residual_screen']).p.notna().sum()))
    add('14 Session pattern','exploratory blocks',len(B14R))
    for s_,r in B15R.items(): add('15 Rhythm robustness','sensitivity variants',12+r['c'][3])
    add('16 Front-foot plant angle','exploratory blocks',int(B16d.rho_p.notna().sum()+B16d.p_beyond_runup.notna().sum()))
    z=pd.read_csv(OUT+'/17_Sequence.csv'); mt=z.metric.astype(str); isp=mt.str.contains(r'chi-square p$|permutation p|hypergeometric p|Spearman p$|cluster-robust p|mixed model p|p beyond approach speed',regex=True)&pd.to_numeric(z.value,errors='coerce').notna()
    fam=isp&mt.str.endswith('Spearman p')&mt.apply(lambda m:(m[:-len('Spearman p')]+'BH q (family of Spearman p values)') in set(mt))
    add('17 Sequence output','screens with false-discovery correction',int(fam.sum())); add('17 Sequence output','exploratory blocks',int((isp&~fam).sum()))
    add('23 Sequence magnitude','exploratory blocks',int(B23L.p.notna().sum()))
    for (b,c),k in PC.items(): add(b,c,k)
    return T
T22=count22()
R22=pd.DataFrame([dict(block=b,category=c,p_values=k) for (b,c),k in T22.items()]); 
R22['_o']=R22.block.str.extract(r'^(\d+)')[0].astype(int); R22=R22.sort_values(['_o','category']).drop(columns='_o')
tot_by=R22.groupby('category').p_values.sum().reindex(CAT).fillna(0).astype(int); GRAND=int(tot_by.sum())
R22out=pd.concat([R22,pd.DataFrame([dict(block='All blocks',category=c,p_values=int(v)) for c,v in tot_by.items()]+[dict(block='All blocks',category='grand total',p_values=GRAND)])],ignore_index=True)
R22out.to_csv(OUT+'/22_Test_count.csv',index=False)
pv=R22.pivot_table(index='block',columns='category',values='p_values',aggfunc='sum',fill_value=0).reindex(columns=CAT,fill_value=0)
pv=pv.loc[sorted(pv.index,key=lambda s:int(re.match(r'\d+',s).group()))]; pv['all categories']=pv.sum(axis=1)
B22_MD=['## 22 Test count','','Every p-value the script produces, counted automatically from the tables each block writes (one count per p-value in a table cell, a CSV row or a model coefficient; confidence intervals, q values and bootstrap or permutation summaries are not counted as separate tests). Categories: main-model terms are the block 0 coefficients of the main variant (M0, M1, M2, all four schemes); planned bowler-level tests are the six Spearman and four OLS p values of block 2; screens with false-discovery correction are blocks 5 and 6 and the block 17 families with a BH q; sensitivity variants are the other block 0 variants (including the random-slope rows), the block 2 band, within-two-workshop and no-arm-position variants, blocks 12, 13, 15 and 19; exploratory blocks are 3, 8, 9, 14, 16, 23 and the remaining block 17 tests (including the four hypergeometric p values of section i; added to the count on 27 Nov 2026, together with the five block 23 p values) and block 27 (checks raised by independent review, added 27 Nov 2026: every p-value that block 27 computes itself; the section j rows copied from blocks 19 and 25 are not counted again) and block 28 (approach speed through the delivery stride, added 27 Nov 2026: every p-value in its sections b to e; the comparison rows, the copy of the block 0 term and the published values carry no counted p-value) and block 29 (checks raised by outside review, added 27 Nov 2026: every p-value that block 29 computes itself, in sections b, d, e and g; the copy of the block 0 terms in section j is not counted again) and block 30 (results by export version, added 28 Nov 2026: every p-value that block 30 computes itself, in sections c, d, e and f). A p-value shown for a scheme counts once per scheme.','','| Block | '+' | '.join(CAT)+' | All categories |','|---|'+'---|'*(len(CAT)+1)]
for b,r in pv.iterrows(): B22_MD.append(f'| {b} | '+' | '.join(str(int(r[c])) for c in CAT)+f' | {int(r["all categories"])} |')
B22_MD.append('| **All blocks** | '+' | '.join(str(int(tot_by[c])) for c in CAT)+f' | {GRAND} |'); B22_MD.append('')

_J=MAIN[('D','main','M1')]['co'].loc['jump_b']; _DM=MAIN[('D','main','M1')]
SUMMARY=('**Summary (every number below is computed in this run; the sections that follow, backed by the CSV files, are authoritative).** Scheme D: '+str(_DM['nb'])+' bowlers and '+str(_DM['n'])+' balls after the stated rules. Primary model M1 (random intercept per bowler; ball order and its square as fixed effects), between-bowler approach speed (jump_b): '+f"{_J.coef:.1f} km/h per m/s (95% CI {_J.lo:.1f} to {_J.hi:.1f}, p {_pf(_J.p)}); fit kept: {_DM['opt']}, {_DM['nagree']} of {_DM['nok']} optimizers agree. "
 +'Bowler level, workshop means removed: Spearman rho for jump '+f"{R['2 Planned tests']['rho jump']['D']:.2f} (p {_pf(R['2 Planned tests']['p jump']['D'])}, n {R['2 Planned tests']['n bowlers (jump rho)']['D']}), for peak run-up {R['2 Planned tests']['rho runup']['D']:.2f}. "
 +f"Share of speed variance between bowlers {R['3 Variance']['between-bowler share']['D']:.2f}. Leave-one-bowler-out R2 for jump plus workshop {R['7 Held-out prediction']['all: jump+ws LOO R2']['D']:.2f}. "
 +f"{GRAND} p-values counted in block 22.")
S_=['D','A','B','C']
for blk,mets in R.items():
    df=pd.DataFrame({s:{k:v.get(s) for k,v in mets.items()} for s in S_}); df.index.name='metric'
    df.to_csv(f'{OUT}/{blk.replace(" ","_")}.csv')
    print('\n=== '+blk); print(df.to_string())
for k in ['full_screen','residual_screen','clipped']: pd.concat(TABLES[k]).to_csv(f'{OUT}/{k}_detail.csv',index=False)
def f(v):
    if v is None or (isinstance(v,float) and np.isnan(v)): return ''
    if isinstance(v,(float,np.floating)): return 'inf' if np.isinf(v) else f'{v:.3g}'
    return str(v)
rf=OUT+'/readings.json'; RD=json.load(open(rf)) if os.path.exists(rf) else {}



# ---- Block 24 (added 27 Nov 2026): descriptives for the paper, on the analysis balls (d, after all stated rules). No random draws; no p-values.
def _b24():
    D=d.copy(); D['bid']=D.person_D
    S=[]  # long-format rows
    def add(sec,meas,lev,grp,n,median=np.nan,p5=np.nan,p95=np.nan,mean=np.nan,sd=np.nan,value=np.nan,note=''):
        S.append(dict(section=sec,measure=meas,level=lev,group=grp,n=n,median=median,p5=p5,p95=p95,mean=mean,sd=sd,value=value,note=note))
    q=lambda v:(float(np.median(v)),float(np.percentile(v,5)),float(np.percentile(v,95)))
    NB=D.bid.nunique(); NBL=len(D)
    VAR=[('peak run-up speed (General.MaxRunUpSpeed/100, m/s)','General.MaxRunUpSpeed'),('jump stride speed (Jump.StrideSpeed/100, m/s)','Jump.StrideSpeed'),('back-foot contact stride speed (BackFootContact.StrideSpeed/100, m/s)','BackFootContact.StrideSpeed'),('front-foot contact stride speed (FrontFootContact.StrideSpeed/100, m/s)','FrontFootContact.StrideSpeed')]
    for lab,c in VAR:
        v=D[c]/100; m_,a_,b_=q(v.values); add('a approach speed',lab,'ball','all',len(v),m_,a_,b_)
        vb=v.groupby(D.bid).mean(); m_,a_,b_=q(vb.values); add('a approach speed',lab,'bowler mean','all',len(vb),m_,a_,b_)
    CH=[('peak run-up to jump stride','General.MaxRunUpSpeed','Jump.StrideSpeed'),('jump stride to back-foot contact','Jump.StrideSpeed','BackFootContact.StrideSpeed'),('back-foot contact to front-foot contact','BackFootContact.StrideSpeed','FrontFootContact.StrideSpeed')]
    for lab,c0,c1 in CH:
        ch=(D[c1]-D[c0])/100; m_,a_,b_=q(ch.values); add('b change in approach speed',lab+' (m/s, later minus earlier)','ball','all',len(ch),m_,a_,b_)
        cb=ch.groupby(D.bid).mean(); m_,a_,b_=q(cb.values); add('b change in approach speed',lab+' (m/s, later minus earlier)','bowler mean','all',len(cb),m_,a_,b_)
    PK=[('hip','SEQ_peak1'),('back','SEQ_peak2'),('shoulder','SEQ_peak3'),('arm','SEQ_peak4')]
    for gl,G in [('all four workshops',D)]+[(w,z) for w,z in D.groupby('ws')]:
        for lab,c in PK:
            m_,a_,b_=q(G[c].values); add('c peak rotation speeds','peak rotation speed, '+lab+' (suit units, deg/s)','ball',gl,len(G),m_,a_,b_)
        P4=G[[c for _,c in PK]].values
        add('c peak rotation speeds','share of balls on which the arm peak is the largest (strictly)','ball',gl,len(G),value=float((P4[:,3]>P4[:,:3].max(1)).mean()),note=f'{int((P4[:,3]==P4[:,:3].max(1)).sum())} balls tie for largest')
        for lab,i0,i1 in [('back larger than hip',0,1),('shoulder larger than back',1,2),('arm larger than shoulder',2,3)]:
            add('c peak rotation speeds','share of balls on which '+lab+' (strictly)','ball',gl,len(G),value=float((P4[:,i1]>P4[:,i0]).mean()))
    sp=D.speed_kmph; m_,a_,b_=q(sp.values); add('d ball speed','ball speed (km/h)','ball','all',len(sp),m_,a_,b_)
    sb=sp.groupby(D.bid).mean(); add('d ball speed','mean ball speed of bowler means (km/h); SD is the sample SD of bowler means','bowler mean','all',len(sb),mean=float(sb.mean()),sd=float(sb.std(ddof=1)))
    for lab,c in [('trunk flexion, release minus front-foot contact forward bend (degrees)','trunk'),('front knee angle at front-foot contact (degrees)','knee')]:
        for gl,G in [('all four workshops',D)]+[(w,z) for w,z in D.groupby('ws')]:
            add('e trunk and knee',lab,'ball',gl,len(G),median=float(G[c].median()))
    jt=D['Jump.JumpTime']
    add('f jump time','Jump.JumpTime, balls at or below 100 ms','ball','all',len(jt),value=int((jt<=100).sum()))
    add('f jump time','Jump.JumpTime, balls exactly 0','ball','all',len(jt),value=int((jt==0).sum()))
    t=D[['speed_kmph','ws','bid']].dropna().rename(columns={'speed_kmph':'v'})
    mx=_MM('v~C(ws)',t,groups=t.bid).fit(reml=True); vb=mx.cov_re.iloc[0,0]; icc=float(vb/(vb+mx.scale))
    add('g reliability','ball speed ICC(1), single ball (block 4 helper: mixed model, workshop fixed, bowler random intercept)','ball','all',len(t),value=icc,note=f'{t.bid.nunique()} bowlers')
    add('g reliability','ball speed reliability of a mean of 2 balls (Spearman-Brown, 2 x ICC / (1 + ICC))','bowler mean of 2 balls','all',len(t),value=float(2*icc/(1+icc)),note=f'{t.bid.nunique()} bowlers')
    Z=pd.DataFrame(S); Z.to_csv(OUT+'/24_Descriptives_for_the_paper.csv',index=False)
    f3=lambda v:'' if v!=v else f'{v:.4g}'
    def tab(sec,cols,hdr):
        z=Z[Z.section==sec]; o=['| '+' | '.join(hdr)+' |','|---|'+'---|'*(len(hdr)-1)]
        for r in z.itertuples(): o.append('| '+' | '.join(f3(getattr(r,c)) if isinstance(getattr(r,c),(float,np.floating)) else str(getattr(r,c)) for c in cols)+' |')
        return o+['']
    M=['## 24 Descriptives for the paper','',f'Computed on the {NBL} analysis balls ({NB} bowlers, scheme D, after all stated rules). No random draws and no p-values. Percentiles are the 5th and 95th with linear interpolation. Bowler level means each bowler\'s own balls first. Approach speeds are the suit stride speeds divided by 100 (m/s). Peak rotation speeds are the four values of General.KinematicSequenceSpeeds in the suit\'s reported order (hip, back, shoulder, arm), in the suit\'s units. Full rows are in 24_Descriptives_for_the_paper.csv.','','### (a) Approach speed (m/s), median and 5th to 95th percentile','']
    M+=tab('a approach speed',['measure','level','n','median','p5','p95'],['Measure','Level','n','Median','5th','95th'])
    M+=['### (b) Change in approach speed between stages (m/s), median and 5th to 95th percentile','']+tab('b change in approach speed',['measure','level','n','median','p5','p95'],['Change','Level','n','Median','5th','95th'])
    M+=['### (c) Peak rotation speeds, overall and by workshop','']+tab('c peak rotation speeds',['group','measure','n','median','p5','p95','value','note'],['Set','Measure','n','Median','5th','95th','Share','Note'])
    M+=['### (d) Ball speed','']+tab('d ball speed',['measure','level','n','median','p5','p95','mean','sd'],['Measure','Level','n','Median','5th','95th','Mean','SD'])
    M+=['### (e) Trunk flexion and front knee angle, median by workshop','']+tab('e trunk and knee',['measure','group','n','median'],['Measure','Workshop','n','Median'])
    M+=['### (f) Jump time and (g) reliability of ball speed','']+tab('f jump time',['measure','n','value'],['Measure','n','Balls'])+tab('g reliability',['measure','n','value','note'],['Measure','Balls','Value','Note'])
    return M
B24_MD=_b24()

BH='**Ball handling.** Rules stated in advance remove physically implausible readings (approach speed 3 to 9 m/s; run-up flight time at most 1000 ms, a longer value being a detection error; speed 60 to 160 km/h). The main model then uses every remaining ball, with each bowler\'s own typical value and a ball-order trend (linear and squared) estimated across all bowlers, so warm-up and within-session change are not averaged away. Bowler averages are used only for simple correlations and the scatter figure. Medians and fastest-ball summaries are sensitivity checks (block 13).'
out=['# SSAC27 rerun, final (Nov 2026)','','Commentary paragraphs written before the 26 November changes were removed; the tables in each section are produced by this run and are authoritative.','',BH,'',SUMMARY,'','D (primary) = 44 bowlers: balls under an ambiguous name are merged only when workshop, name and capture date all match; other balls keep their capture ID. A = 53 capture IDs. B = 43 bowlers, all same-name IDs merged within workshop. C = A with the ambiguous names dropped (35 bowlers). Data: data/balls.csv. Filter: speed present and 300 <= run-up speed <= 900 and 300 <= stride (jump) speed <= 900 (3 to 9 m/s). The last rule removes '+str(RULE['either rule'][0])+' ball ('+str(RULE['either rule'][1])+' bowler under capture IDs). Tier 1 rules then drop any ball whose largest run-up flight time exceeds 1000 ms or whose speed is outside 60-160 km/h: '+str(T1TXT[('either tier 1 rule','D')][0])+' balls (flight time '+str(T1TXT[('run-up flight time > 1000 ms','D')][0])+', speed '+str(T1TXT[('speed outside 60-160 km/h','D')][0])+') from '+str(T1TXT[('either tier 1 rule','D')][1])+' bowlers in D, '+str(T1TXT[('either tier 1 rule','D')][2])+' bowlers lost; '+str(len(d))+' balls remain. Bowler level means each bowler\'s balls; "centred" means workshop mean subtracted.','']
out+=MAIN_MD
for blk,mets in R.items():
    SS=['D','A'] if blk.startswith('13') else S_
    out+=[f'## {blk}','','| Metric | '+' | '.join(LAB[x] for x in SS)+' |','|---|'+'---|'*len(SS)]
    for k,v in mets.items():
        isp=(k.startswith('p ') or ' p ' in k or k.endswith(' p') or k.endswith(': p') or ' p ' in (k+' ')) and 'beyond' not in k or k.endswith('p beyond run-up')
        cells=[('<0.001' if (isp and isinstance(v.get(s),(float,np.floating)) and v.get(s)<0.001) else f(v.get(s))) for s in SS]
        out.append('| '+k+' | '+' | '.join(cells)+' |')
    out+=['']
    if blk.startswith('13'): out+=['Note on the "'+NEW_LAB+'" variant: Worthington (2010) averaged each bowler\'s best three of six maximum-pace deliveries with good marker data; picking each bowler\'s three fastest balls is the closest match available here, since we have no marker-loss information. Ties in speed are broken by data order (stable sort).','']
out+=B14_MD+B15_MD+B16_MD+B17_MD+B18_MD+B19_MD+B20_MD+B21_MD+B22_MD+B23_MD+B24_MD+B25_MD+B27_MD+B28_MD+B29_MD+B30_MD
open(OUT+'/results.md','w').write('\n'.join(out))
print('\nwrote md')
