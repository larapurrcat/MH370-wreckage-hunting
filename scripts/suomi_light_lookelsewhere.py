"""Look-elsewhere test for the 18:55 light: fit Inmarsat paths through EACH bright dot in the 7 Mar VIIRS scene
(the 15 distinct sources found by viirs_light_measure.py) and compare fit quality with the candidate light.
Model code copied from notebooks/02_flight_path_fit.ipynb. Run from repo root: python scripts/suomi_light_lookelsewhere.py"""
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
LR=(6.80,96.40); LR_S=t2s("18:22:12"); s1=t2s("19:41:03"); SRC_S=t2s("18:55:37")
srcs=[(3.576,94.274),(3.159,94.182),(5.545,92.395),(4.890,93.056),(5.928,93.028),(5.739,93.765),(4.512,95.469),(3.497,94.208),(3.729,96.207),(2.907,94.980),(4.014,95.467),(5.379,96.025),(5.628,95.501),(4.026,95.684),(5.369,94.129)]
rng=np.random.default_rng(1)
def run(S,mode,N=60000):
    def score(P):
        lat0,lon0,gs,trk=P; out=simulate(lat0,lon0,gs,trk,mode); chi=np.zeros(len(lat0))
        for (t,bfo_m,bto_m),(bto,bfo,*_) in zip(HS,out):
            chi+=((bto-bto_m)/43.0)**2
            if t!="00:19:29": chi+=((bfo-bfo_m)/7.0)**2
        ok=gc(lat0,lon0,*LR)<=520*1.852*(s1-LR_S)/3600
        if S is not None:
            dC=gc(lat0,lon0,*S); ok&=np.abs(dC/1.852/((s1-SRC_S)/3600)-gs)<=40
            ok&=gc(*LR,*S)<=520*1.852*(SRC_S-LR_S)/3600
        return np.where(ok,chi,np.inf),out[-1][2]
    P=np.stack([rng.uniform(-4,12,N),rng.uniform(88,100,N),rng.uniform(350,520,N),rng.uniform(140,230,N)])
    chi,el=score(P)
    for it in range(4):
        f=np.isfinite(chi)
        if not f.any(): return np.inf,np.nan
        w=np.where(f,np.exp(-(chi-chi[f].min())/2),0); w/=w.sum()
        P=P[:,rng.choice(N,N,p=w)]+rng.normal(size=(4,N))*(np.array([.3,.3,4,1.5])[:,None]*.6**it)
        chi,el=score(P)
    f=np.isfinite(chi); g=chi<chi[f].min()+6
    return chi[f].min(), np.median(el[g])
for mode in ['greatcircle','loxodrome']:
    c0,e0=run(None,mode); print(f"{mode} no light: best chi2 {c0:.1f}, end {-e0:.1f}S",flush=True)
    for S in srcs:
        c,e=run(S,mode); print(f"{mode} via {S[0]:.3f}N {S[1]:.3f}E: best chi2 {c:.1f} (Δ {c-c0:+.1f}), end {-e:.1f}S",flush=True)
