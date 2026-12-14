"""Layer 1 cross-check of the Ulich-Bodin "Candidate Suomi Light" (Iannello, 13 Dec 2026).
Forces Inmarsat-fitted paths to pass through the light at 18:55:37 UTC and reports where they meet the 7th arc.
Model code is copied from notebooks/02_flight_path_fit.ipynb. Run from the repo root: python scripts/suomi_light_test.py"""
# Setup: install the map library if needed
import subprocess, sys

import warnings; warnings.filterwarnings('ignore')
import numpy as np, pandas as pd

C = 299792.458  # km/s
A, F = 6378.137, 1/298.257223563
E2 = F*(2-F)
def ecef(lat, lon, h=0.0):
    lat, lon = np.radians(lat), np.radians(lon)
    N = A/np.sqrt(1-E2*np.sin(lat)**2)
    return np.stack([(N+h)*np.cos(lat)*np.cos(lon), (N+h)*np.cos(lat)*np.sin(lon), (N*(1-E2)+h)*np.sin(lat)], -1)
def t2s(hms, day=7):
    h,m,s = [float(x) for x in hms.split(':')]
    if h < 12: h += 24
    return h*3600+m*60+s
SAT = pd.DataFrame([
 ("16:30:00",18122.9,38080.0,828.5,0.00216,-0.00107,0.06390),
 ("16:45:00",18124.8,38079.0,884.2,0.00212,-0.00114,0.05980),
 ("16:55:00",18126.1,38078.3,919.2,0.00209,-0.00118,0.05693),
 ("17:05:00",18127.3,38077.6,952.5,0.00206,-0.00120,0.05395),
 ("18:25:00",18136.7,38071.8,1148.5,0.00188,-0.00117,0.02690),
 ("19:40:00",18145.1,38067.0,1206.3,0.00189,-0.00092,-0.00148),
 ("20:40:00",18152.1,38064.0,1159.7,0.00200,-0.00077,-0.02422),
 ("21:40:00",18159.5,38061.3,1033.8,0.00212,-0.00076,-0.04531),
 ("22:40:00",18167.2,38058.3,837.2,0.00211,-0.00096,-0.06331),
 ("00:10:00",18177.5,38051.7,440.0,0.00160,-0.00151,-0.08188),
 ("00:20:00",18178.4,38050.8,390.5,0.00150,-0.00158,-0.08321)],
 columns=["t","x","y","z","vx","vy","vz"])
SAT["s"] = SAT.t.map(t2s)
def sat_state(s):
    p = np.array([np.interp(s, SAT.s, SAT[k]) for k in "xyz"])
    v = np.array([np.interp(s, SAT.s, SAT["v"+k]) for k in "xyz"])
    return p, v
GES = np.array([-2368.8, 4881.1, -3342.0])
KLIA = np.array([-1293.0, 6238.3, 303.5])
F_UP, F_DOWN = 1646.6525e6, 3615.1525e6
BIAS_BTO = -495679.0
SATAFC = pd.DataFrame([("16:30:00",29),("16:42:31",27),("16:55:53",26),("17:07:19",24),("18:25:27",11),("18:39:58",8),("19:41:03",-1),("20:41:05",-1),("21:41:27",-18),("22:41:22",-29),("23:14:00",-33),("00:11:00",-38),("00:19:29",-38)],columns=["t","hz"])
SATAFC["s"]=SATAFC.t.map(t2s)
NOMSAT = ecef(0.0, 64.5, 35786.0)
def ring_range(bto, s):
    p,_ = sat_state(s)
    return C*(bto-BIAS_BTO)*1e-6/2 - np.linalg.norm(p-GES)
def enu_to_ecef_vel(lat, lon, ve, vn, vu=0.0):
    la, lo = np.radians(lat), np.radians(lon)
    e = np.array([-np.sin(lo), np.cos(lo), 0])
    n = np.array([-np.sin(la)*np.cos(lo), -np.sin(la)*np.sin(lo), np.cos(la)])
    u = np.array([np.cos(la)*np.cos(lo), np.cos(la)*np.sin(lo), np.sin(la)])
    return ve*e+vn*n+vu*u
def predict_bfo(lat, lon, h, gs_kts, track_deg, s, vs_fpm=0.0):
    r = ecef(lat, lon, h); ps, vs = sat_state(s)
    g = gs_kts*1.852/3600
    va = enu_to_ecef_vel(lat, lon, g*np.sin(np.radians(track_deg)), g*np.cos(np.radians(track_deg)), vs_fpm*0.3048/60/1000)
    u = (ps-r)/np.linalg.norm(ps-r)
    up = -(F_UP/C)*np.dot(vs-va, u)
    un = (NOMSAT-r)/np.linalg.norm(NOMSAT-r)
    comp = -(F_UP/C)*np.dot(va, un)
    w = (GES-ps)/np.linalg.norm(GES-ps)
    down = (F_DOWN/C)*np.dot(vs, w)
    satafc = np.interp(s, SATAFC.s, SATAFC.hz)
    return dict(up=up, comp=comp, down=down, satafc=satafc, bias=150.0, bfo=up+comp+down+satafc+150.0)
def sat_state_v(s):
    return sat_state(s)
def enu_basis(lat, lon):
    la, lo = np.radians(lat), np.radians(lon)
    e = np.stack([-np.sin(lo), np.cos(lo), 0*lo], -1)
    n = np.stack([-np.sin(la)*np.cos(lo), -np.sin(la)*np.sin(lo), np.cos(la)], -1)
    return e, n
def predict(lat, lon, gs_kts, trk, s, h=10.668):
    r = ecef(lat, lon, h); ps, vs = sat_state(s)
    g = gs_kts*1.852/3600
    e, n = enu_basis(lat, lon)
    va = (g*np.sin(np.radians(trk)))[...,None]*e + (g*np.cos(np.radians(trk)))[...,None]*n
    d = ps - r; R = np.linalg.norm(d, axis=-1); u = d/R[...,None]
    up = -(F_UP/C)*np.einsum('...i,...i', vs - va, u)
    dn = NOMSAT - r; un = dn/np.linalg.norm(dn, axis=-1)[...,None]
    comp = -(F_UP/C)*np.einsum('...i,...i', va, un)
    w = (GES-ps)/np.linalg.norm(GES-ps); down = (F_DOWN/C)*np.dot(vs, w)
    bfo = up + comp + down + np.interp(s, SATAFC.s, SATAFC.hz) + 150.0
    bto = 2*(R + np.linalg.norm(ps-GES))/C*1e6 + BIAS_BTO
    return bto, bfo
RE = 6371.0
def step(lat, lon, trk, gs_kts, dt, mode):
    d = gs_kts*1.852/3600*dt/RE   # angular distance rad
    la, lo, t = np.radians(lat), np.radians(lon), np.radians(trk)
    if mode == 'loxodrome':
        la2 = la + d*np.cos(t)
        lo2 = lo + d*np.sin(t)/np.cos((la+la2)/2)
        return np.degrees(la2), np.degrees(lo2), trk
    # great circle
    la2 = np.arcsin(np.sin(la)*np.cos(d) + np.cos(la)*np.sin(d)*np.cos(t))
    lo2 = lo + np.arctan2(np.sin(t)*np.sin(d)*np.cos(la), np.cos(d) - np.sin(la)*np.sin(la2))
    # new initial bearing continuing along GC = reverse bearing + 180
    y = np.sin(lo - lo2)*np.cos(la); x = np.cos(la2)*np.sin(la) - np.sin(la2)*np.cos(la)*np.cos(lo - lo2)
    back = np.degrees(np.arctan2(y, x))
    return np.degrees(la2), np.degrees(lo2), (back + 180) % 360
HS = [("19:41:03",111,11500),("20:41:05",141,11740),("21:41:27",168,12780),("22:41:22",204,14540),("00:11:00",252,18040),("00:19:29",182,18400)]
def simulate(lat0, lon0, gs, trk0, mode, t0="19:41:03"):
    s0 = t2s(t0); lat, lon, trk = lat0.copy(), lon0.copy(), trk0.copy()
    out = []; s = s0
    for t, bfo_m, bto_m in HS:
        st = t2s(t)
        while s < st - 1e-6:
            dt = min(60.0, st - s)
            lat, lon, trk = step(lat, lon, trk, gs, dt, mode); s += dt
        bto, bfo = predict(lat, lon, gs, trk, st)
        out.append((bto, bfo, lat.copy(), lon.copy(), trk.copy()))
    return out
RE=6371.0
def gc(la1,lo1,la2,lo2):
    la1,lo1,la2,lo2=map(np.radians,(la1,lo1,la2,lo2))
    a=np.sin((la2-la1)/2)**2+np.cos(la1)*np.cos(la2)*np.sin((lo2-lo1)/2)**2
    return 2*RE*np.arcsin(np.sqrt(a))
LR=(6.80,96.40); LR_S=t2s("18:22:12")
CSL=(5.35385,94.21238); CSL_S=t2s("18:55:37")
CSL0=(5.36855,94.12915)
d=gc(*LR,*CSL); dt=(CSL_S-LR_S)/3600
print(f"last radar -> CSL: {d:.0f} km = {d/1.852:.0f} NM in {dt*60:.1f} min -> {d/1.852/dt:.0f} kt straight-line")
# BTO check at 18:25:27 (arc 'zero') irrelevant; check 19:41 ring distance from CSL
s1=t2s("19:41:03"); ps,_=sat_state(s1); R1=ring_range(11500,s1)
# min distance from CSL to arc1
lats=np.arange(-10,15,0.01)
from scipy.optimize import brentq
def arc_lon(bto,s,lat,h=10.668):
    p,_=sat_state(s);R=ring_range(bto,s)
    try: return brentq(lambda lo: np.linalg.norm(ecef(lat,lo,h)-p)-R, 80, 101)
    except: return np.nan
pts=[(la,arc_lon(11500,s1,la)) for la in lats]
pts=np.array([p for p in pts if not np.isnan(p[1])])
dd=gc(CSL[0],CSL[1],pts[:,0],pts[:,1])
print(f"closest arc-1 point to CSL: {dd.min():.0f} km ({dd.min()/1.852:.0f} NM) at {pts[dd.argmin()]}; 45.4 min at 470 kt = {470*1.852*(s1-CSL_S)/3600:.0f} km")

rng=np.random.default_rng(7)
SIG_BTO,SIG_BFO=43.0,7.0
def score(P,mode,constraint):
    lat0,lon0,gs,trk=P
    out=simulate(lat0,lon0,gs,trk,mode)
    chi=np.zeros(len(lat0))
    for (t,bfo_m,bto_m),(bto,bfo,*_) in zip(HS,out):
        chi+=((bto-bto_m)/SIG_BTO)**2
        if t!="00:19:29": chi+=((bfo-bfo_m)/SIG_BFO)**2
    dR=gc(lat0,lon0,*LR); reach=dR<=520*1.852*(s1-LR_S)/3600
    if constraint=='none': ok=reach
    else:
        dC=gc(lat0,lon0,*CSL); tC=(s1-CSL_S)/3600
        if constraint=='reach': ok=reach&(dC<=520*1.852*tC)
        else:  # straight from CSL at same ground speed, +-40 kt slack
            ok=reach&(np.abs(dC/1.852/tC-gs)<=40)
    return np.where(ok,chi,np.inf),out[-1][2],out[-1][3]
res={}
for mode in ['loxodrome','greatcircle']:
  for con in ['none','reach','straight']:
    N=150000
    P=np.stack([rng.uniform(-2,12,N),rng.uniform(88,100,N),rng.uniform(350,520,N),rng.uniform(140,230,N)])
    chi,el,eo=score(P,mode,con)
    for it in range(5):
        f=np.isfinite(chi)
        w=np.where(f,np.exp(-(chi-chi[f].min())/2),0); w/=w.sum()
        idx=rng.choice(N,N,p=w)
        P=P[:,idx]+rng.normal(size=(4,N))*(np.array([.3,.3,4,1.5])[:,None]*.6**it)
        chi,el,eo=score(P,mode,con)
    f=np.isfinite(chi); good=chi<chi[f].min()+6
    print(f"{mode:11s} {con:9s} best chi2={chi[f].min():5.1f}  end lat 5-95%: {-np.percentile(el[good],95):.1f}..{-np.percentile(el[good],5):.1f}S median {-np.median(el[good]):.2f}S {np.median(eo[good]):.2f}E  gs {np.median(P[2][good]):.0f} trk {np.median(P[3][good]):.0f}  frac in 33-36.2S {np.mean((el[good]<-33)&(el[good]>-36.2)):.2f}")
    res[(mode,con)]=dict(el=el[good],eo=eo[good],P=P[:,good],chi=chi[good])

import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
g=pd.read_csv('data/layer4/gaps_in_2014_17_coverage.csv')
fig,ax=plt.subplots(figsize=(8,8),facecolor='white')
lat=np.arange(-40,-31,.02); lon=np.arange(86,97,.02); LON,LAT=np.meshgrid(lon,lat)
ps,_=sat_state(t2s("00:19:29"))
ax.contour(LON,LAT,np.linalg.norm(ecef(LAT,LON,10.668)-ps,axis=-1),levels=[ring_range(18400,t2s("00:19:29"))],colors='k',linewidths=1.2)
for key,mk,lab in [(('greatcircle','none'),'.', 'all paths that fit the pings'),(('loxodrome','none'),'.',None),
                   (('greatcircle','straight'),'x','paths forced through the satellite light'),(('loxodrome','straight'),'x',None)]:
    r=res[key]; i=slice(None,None,max(1,len(r['el'])//1500))
    ax.scatter(r['eo'][i],r['el'][i],s=6 if mk=='.' else 10,marker=mk,c='0.65' if mk=='.' else 'k',alpha=.5,lw=.6,label=lab)
ax.scatter(g.lon,g.lat,s=g.area_km2*1.2+8,facecolors='none',edgecolors='k',lw=1,label='gaps in 2014–17 sonar (size = area)')
for n,(la,lo) in {'UGIB 2020':(-34.23,93.78),'Ulich–Bodin 2026':(-37.4,89.4)}.items():
    ax.plot(lo,la,'*',c='k',ms=13); ax.text(lo+.15 if n.startswith('UGIB') else lo-2.4, la+.12 if n.startswith('UGIB') else la-.35, n,fontsize=10,bbox=dict(fc='white',ec='none',pad=1))
ax.axhspan(-39,-35.2,color='0.92',zorder=-1); ax.text(86.2,-35.5,'public sonar: 85–100% of ±25 NM band covered',fontsize=8,color='0.3')
ax.text(93.4,-33.0,'7th arc',fontsize=9)
ax.set_xlim(86,97);ax.set_ylim(-39.5,-32);ax.set_xlabel('longitude °E');ax.set_ylabel('latitude °');ax.grid(alpha=.2)
ax.legend(loc='upper left',fontsize=8,frameon=False)
ax.set_title('If the 18:55 light was MH370, where does it lead?',fontsize=13)
plt.savefig('figures/mh370_suomi_light_test.png',dpi=160,bbox_inches='tight')
