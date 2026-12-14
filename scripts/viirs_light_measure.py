"""Re-measure the 18:55 UTC 'Candidate Suomi Light' in NASA's VIIRS Day/Night Band data,
and ask how often the surrounding open sea produces a dot as bright.
Usage: python scripts/viirs_light_measure.py /path/to/folder_with_VNP02DNB_and_VNP03DNB_files
Files (NASA LAADS, collection 5200, Earthdata login): see docs/suomi-light-assessment.md."""
import sys, glob, os, numpy as np, h5py
from scipy import ndimage
D = sys.argv[1]
CSL = (5.36855, 94.12915)          # sea-level position given by Ulich & Bodin
PASSES = {'6 Mar 19:12': 'A2014065.1912', '7 Mar 18:54': 'A2014066.1854', '8 Mar 18:36': 'A2014067.1836'}
R = 1e9                              # W/cm2/sr -> nW/cm2/sr
def load(tag):
    f = h5py.File(glob.glob(os.path.join(D, f'VNP02DNB.{tag}*.nc'))[0], 'r')
    g = h5py.File(glob.glob(os.path.join(D, f'VNP03DNB.{tag}*.nc'))[0], 'r')
    rad = f['observation_data/DNB_observations'][:].astype('f8'); rad[rad < -900] = np.nan; rad *= R
    G = g['geolocation_data']
    lat, lon = G['latitude'][:], G['longitude'][:]
    lwm = G['land_water_mask'][:]
    sz = G['sensor_zenith'][:]*0.01; lz = G['lunar_zenith'][:]*0.01; solz = G['solar_zenith'][:]*0.01
    t = f['scan_line_attributes/ev_mid_time'][:]
    return rad, lat, lon, lwm, sz, lz, solz, t
def km(lat1, lon1, lat2, lon2):
    return 6371*np.hypot(np.radians(lat2-lat1), np.radians(lon2-lon1)*np.cos(np.radians(lat1)))
out = {}
for name, tag in PASSES.items():
    rad, lat, lon, lwm, sz, lz, solz, t = load(tag)
    d = km(CSL[0], CSL[1], lat, lon); i, j = np.unravel_index(np.nanargmin(d), d.shape)
    w = 3; win = rad[i-w:i+w+1, j-w:j+w+1]; a, b = np.unravel_index(np.nanargmax(win), win.shape); pi, pj = i-w+a, j-w+b
    ring = rad[pi-15:pi+16, pj-15:pj+16].copy(); ring[10:21, 10:21] = np.nan   # annulus 5..15 px
    bg = np.nanmedian(ring); sig = 1.4826*np.nanmedian(np.abs(ring-bg))
    peak = rad[pi, pj]; ex = peak-bg
    sec = t[pi//16] ; hh = (sec % 86400)
    print(f"\n== {name} pass ==  nearest pixel {d[i,j]:.2f} km from CSL; sensor zenith {sz[pi,pj]:.1f}°, moon zenith {lz[pi,pj]:.0f}°, sun zenith {solz[pi,pj]:.0f}°")
    print(f"brightest pixel within ±{w} px: {peak:.3f} nW/cm²/sr at {lat[pi,pj]:.5f}N {lon[pi,pj]:.5f}E ({km(CSL[0],CSL[1],lat[pi,pj],lon[pi,pj]):.2f} km from CSL)")
    print(f"local background {bg:.3f}, robust noise {sig:.3f} -> excess {ex:.3f} = {ex/sig:.1f} sigma")
    print("7x7 pixels around it (nW/cm²/sr):"); print(np.array2string(rad[pi-3:pi+4, pj-3:pj+4], precision=2, max_line_width=200))
    # look-elsewhere: open water within 300 km, away from swath edge, same kind of local test everywhere
    C = 450   # work on a ±450-pixel crop (~±330 km) to keep it fast
    s0, s1 = slice(max(pi-C, 0), pi+C), slice(max(pj-C, 0), pj+C)
    rad, lat, lon, lwm, sz, d = rad[s0, s1], lat[s0, s1], lon[s0, s1], lwm[s0, s1], sz[s0, s1], d[s0, s1]
    sea = ~np.isin(lwm, [1, 2, 3, 4])   # VIIRS land/water mask: 1 = land, 2-4 = coast/inland water
    box = (d < 300) & sea & (sz < 60) & np.isfinite(rad)
    med = ndimage.median_filter(np.nan_to_num(rad, nan=np.nanmedian(rad)), size=21)
    mad = 1.4826*ndimage.median_filter(np.abs(np.nan_to_num(rad, nan=0)-med), size=21)
    sigmap = (rad-med)/np.where(mad > 0, mad, np.nan)
    excess = rad-med
    lmax = (rad == ndimage.maximum_filter(np.nan_to_num(rad, nan=-1), size=5)) & box
    # exclude anything touching land within 3 px
    nearland = ndimage.binary_dilation(~sea, iterations=3); lmax &= ~nearland
    area = box.sum()*0.742*0.742   # DNB pixels are ~742 m square-ish across the swath
    n_ex = int((lmax & (excess >= ex)).sum()); n_sig = int((lmax & (sigmap >= min(ex/sig, 11))).sum())
    print(f"look-elsewhere (open sea within 300 km, {area:,.0f} km², {box.sum():,} px): dots with excess ≥ {ex:.2f}: {n_ex}; dots ≥ {min(ex/sig,11):.1f} sigma: {n_sig}")
    if n_ex:
        print(f"  -> about one such dot per {area/n_ex:,.0f} km² of open sea")
        ii, jj = np.where(lmax & (excess >= ex))
        for a_, b_ in sorted(zip(ii, jj), key=lambda p: -excess[p])[:12]:
            print(f"    {lat[a_,b_]:.4f}N {lon[a_,b_]:.4f}E  excess {excess[a_,b_]:.2f}  {sigmap[a_,b_]:.1f}σ  {d[a_,b_]:.0f} km from CSL")
    ii_, jj_ = np.where(lmax & (excess >= ex)); np.save(f'dots_{tag}.npy', np.c_[lat[ii_, jj_], lon[ii_, jj_], excess[ii_, jj_]])
    ci, cj = pi-max(pi-C, 0), pj-max(pj-C, 0)   # position inside the crop
    out[name] = dict(rad=rad[ci-40:ci+41, cj-40:cj+41], peak=peak, ex=ex, sig=sig, n_ex=n_ex, area=area)
np.save('/tmp/viirs_cutouts.npy', out, allow_pickle=True)
