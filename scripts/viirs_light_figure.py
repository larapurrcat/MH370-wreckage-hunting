"""Three-night cutouts around the light. Run after viirs_light_measure.py (reads /tmp/viirs_cutouts.npy)."""
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
o = np.load('/tmp/viirs_cutouts.npy', allow_pickle=True).item()
fig, ax = plt.subplots(1, 3, figsize=(13, 4.8), facecolor='white')
for a, (name, r) in zip(ax, o.items()):
    img = r['rad']; c = img.shape[0]//2
    a.imshow(img, cmap='gray', vmin=np.nanpercentile(img, 5), vmax=1.0, interpolation='nearest')
    a.add_patch(plt.Circle((c, c), 6, fill=False, ec='k', lw=1.2)); a.add_patch(plt.Circle((c, c), 6.8, fill=False, ec='w', lw=.6))
    a.set_xticks([]); a.set_yticks([])
    a.set_title(f"{name} UTC\nbrightest pixel {r['peak']:.2f} nW/cm²/sr, {r['ex']/r['sig']:.1f}σ", fontsize=10)
fig.suptitle('Same patch of sea, three nights (VIIRS Day/Night Band, 81 × 81 pixels ≈ 60 km across)', fontsize=12)
fig.text(.5, .02, 'Circle: the claimed light at 5.36855°N 94.12915°E. Only the 7 March pass shows it.', ha='center', fontsize=9)
plt.savefig('figures/mh370_viirs_three_nights.png', dpi=160, bbox_inches='tight')
