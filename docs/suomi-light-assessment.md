# The 18:55 UTC "Candidate Suomi Light": an independent check (14 Dec 2026)

**Source:** Victor Iannello, ["Was MH370 Detected by an Earth Observation Satellite?"](https://mh370.radiantphysics.com/2026/12/13/was-mh370-detected-by-an-earth-observation-satellite/) (13 Dec 2026), summarising work by Bobby Ulich and Fredrik Bodin. Also covered by [mh370map.com](https://mh370map.com/mh370-satellite-light) and [Changing Times](https://changingtimes.substack.com/p/mystery-point-of-light-found-in-weather). The authors call it a hypothesis, not an identification. So do we.

## The claim in one paragraph
Suomi NPP's VIIRS Day/Night Band (750 m pixels, a camera sensitive enough to see a lit ship at night) recorded a faint point of light at **18:55:37 UTC on 7 Mar 2014** at 5.36855°N 94.12915°E, NW of Sumatra, 33 minutes after MH370's last military radar fix. Radiance 0.99 nW/cm²/sr, about 0.74 above background, quoted as ~11 sigma. Corrected for parallax at FL380 the aircraft would be at **5.35385°N 94.21238°E**. The authors argue the brightness matches a 777's lit tail logo, that 9M-MRO shows up the same way on 2 Mar (MH195) and 6 Mar, and that a 186° constant-track path through the light meets the 7th arc near **37.4°S** (~89.3°E), not the ~34.2°S UGIB point Ocean Infinity is searching now.

## The satellite data it rests on
| Data | Where it lives | Can we get it openly? |
|---|---|---|
| VIIRS DNB granule `VNP02DNB.A2014066.1854.002` (7 Mar, 18:54 UTC) + geolocation `VNP03DNB` | NASA LAADS DAAC | Yes, with a free NASA Earthdata login. The LAADS host isn't on this project's cloud allowlist yet. |
| Same for 2 Mar and 6 Mar 2014 passes (earlier 9M-MRO lights) | NASA LAADS DAAC | Same |
| NOAA reprocessed DNB SDR on AWS (`noaa-jpss` bucket) | Public, no login | **No:** the archive starts 20 Apr 2014, so March 2014 isn't there (checked 14 Dec). |
| Ship positions near the light | Global Fishing Watch AIS (used in the blog comments) | Free account |
| VIIRS Boat Detection catalogue (NOAA/Colorado School of Mines EOG) | eogdata.mines.edu | Free account. It's built from the same DNB band, so it's a ready-made "fishing boat or not" check. |

## What we tested (layer 1 cross-check)
Script: [scripts/suomi_light_test.py](../scripts/suomi_light_test.py), using the exact model from notebook 02 (BTO and BFO, no winds). We forced every candidate path to fly straight from the light at 18:55:37 to its 19:41 position at the same ground speed it then holds south (±40 kt).

| Path type | Unconstrained end of flight | Forced through the light |
|---|---|---|
| Constant true track | 33.9–35.1°S (median 34.5°S) | **36.3–37.1°S** (median 36.7°S, 90.6°E) |
| Great circle | 33.7–38.0°S (median 35.7°S) | **36.7–37.6°S** (median 37.1°S, 90.0°E) |

Fit quality barely changes (best χ² 6.4–6.9 for 11 data points in every case). **The Inmarsat data alone can't tell the two stories apart; the light is what moves the end point.** Our numbers land within ~0.3–0.7° of the Ulich–Bodin 37.4°S, using code written independently of theirs.

Timing check: the light is only 157 NM from the 18:22 radar fix (282 kt in a straight line), so the aircraft must have dog-legged. Flying 296° at 480 kt until ~18:38 and then turning south reaches the light at ~500 kt, which fits the authors' 18:36–18:40 turn.

## The link to layer 4 (our sonar coverage map)
37.4°S sits in the **best-covered part of the public 2014–17 sonar record**: 99–100% of the ±25 NM band and ~90% of the ±40 NM band between 37.0°S and 37.9°S. So if the light was MH370, one of these must be true:
1. the wreck lies more than ~25–40 NM from the arc (a long glide);
2. it lies in one of the small holes: gap #4 (≈100 km² at 37.48°S 90.12°E, ~47 km SE of the arc), gaps #12 and #18 (≈22 and 15 km² at 37.33–37.36°S 90.20°E, ~37–41 km SE), or gap #3 (≈141 km² at 36.67°S 91.57°E, ~58 km SE); or
3. the 2014–17 sonar passed over it without a detection.

![test](../figures/mh370_suomi_light_test.png)

## Reasons for caution
- **Look-elsewhere effect.** One independent re-check (reported by mh370map.com) rated the light weaker and estimated that ~1 in 6 similar patches of nearby open sea hold a speck as bright. "11 sigma at one pixel" and "how often does the sea make a speck like this" are different questions.
- **Unlit boats.** No AIS ship was at the spot, but small fishing boats without AIS can't be ruled out. The authors say so too.
- **Lights on?** Nobody knows whether the logo lights were on that night.
- **Not peer reviewed**, and the full Ulich–Bodin report is invite-only.

## Verdict for now
Credible enough to log as a **competing hypothesis in layer 5**, not strong enough to replace the UGIB/our 34.5°S fit. Its biggest value to us is that it's testable with open data, and our layer 4 map already says where a 37.4°S wreck could be hiding.


## Update, 14 Dec (evening): we measured the pixel ourselves
Downloaded NASA's raw Day/Night Band files (LAADS collection 5200, VNP02DNB + VNP03DNB) for the three night passes over the spot: 6 Mar 19:12, **7 Mar 18:54** and 8 Mar 18:36 UTC. Scripts: [scripts/viirs_light_measure.py](../scripts/viirs_light_measure.py) and [scripts/viirs_light_figure.py](../scripts/viirs_light_figure.py).

**1. The light is real and the authors' numbers reproduce exactly.** The pixel at 5.36855°N 94.12915°E reads **0.989 nW/cm²/sr** against a local background of 0.252 and noise of 0.065, so it's **0.737 above background, 11.3σ**. The moon and sun were well below the horizon. The pixel directly below it (the next scan line) is also raised at 0.55, so the light spills into a second pixel.

**2. It's absent on the nights before and after.** On 6 Mar the brightest pixel near the spot is 1.9σ, and on 8 Mar it's 2.2σ. Both are ordinary noise. So it isn't a rig, a buoy or an anchored ship. A boat that was there on only one night can't be ruled out this way.

![three nights](../figures/mh370_viirs_three_nights.png)

**3. It isn't unique in the scene, and this is the look-elsewhere test.** On the 7 Mar pass we scanned all open sea within 300 km of the spot (≈261,000 km², away from coasts) using the same local test. **23 dots are at least as bright** (excess ≥ 0.74 nW/cm²/sr), about **one per 11,000 km²**. Several are clusters, like a fishing fleet near 3.5°N 94.2°E. The nearest is 58 km away, at 5.74°N 93.77°E.
- A circle 10 km across that is fixed *in advance* has roughly a 1 in 140 chance of containing one by luck. That's what makes the claim interesting.
- But the area the aircraft could have reached by 18:55 is tens of thousands of km², and that holds a handful of such dots. If the path is drawn *after* picking a dot, the match carries far less weight. The key question for Ulich and Bodin is how tightly the BTO/BFO data alone (without the light) pin the 18:55 position, and how many of these 23 dots fall inside that zone.
- This differs from the "1 in 6 patches" figure quoted by mh370map.com, which probably used smaller patches or a lower threshold. Our rate is for dots at least as bright as this one.

**Updated verdict:** the measurement is solid. Whether the light was MH370 now depends on the *prior* position constraint at 18:55, not on the pixel. It stays a competing scenario in layer 5.


## Update, 14 Dec (late): what NOAA/EOG's own boat detector says
EOG's VIIRS Boat Detection (VBD v23, reprocessed "final" daily files for the Indonesia region; free EOG login, CC-BY 4.0) runs an automated detector on the same Day/Night Band images. Files read: `VBD_npp_d2014030{6,7,8}_idn_noaa_ops_v23.csv.gz`, rows within 2–9°N 91–97.5°E.

| Night | Detection within 30 km of the light? | Nearest other detection |
|---|---|---|
| 6 Mar 19:14 | none | 62.6 km NW (5.838°N 93.817°E, QF 1 "boat") |
| **7 Mar 18:55:37** | **yes, 0.0 km: 5.3686°N 94.1296°E, Rad 0.75, QF 3 "blurry detection"** | 57.6 km NW (5.739°N 93.766°E, QF 1 "boat") |
| 8 Mar 18:36 | none | 61.4 km NW (5.827°N 93.820°E, QF 1 "boat") |

What this adds:
- **An independent, automated pipeline flagged the light.** That confirms it is a real detection and not an artefact of how anyone processed the image.
- **EOG did not rate it a clean "boat".** It gave it quality flag 3, "blurry", because its sharpness index is 0.30, below EOG's 0.4 threshold. This matches the second raised pixel we saw.
- **It looks just like the authors' "probable fishing vessel" 73 km to the south.** That light, at 4.735°N 94.319°E, is also QF 3 with almost the same numbers (Rad 0.69, sharpness 0.29). Typical lit fishing boats in the same scene are sharp: the one 58 km NW has sharpness 0.56 and QF 1.
- The light 58–62 km NW appears on all three nights, so it's a persistent boat or structure. Nothing like that appears at the candidate spot.
- **Reading:** "blurry" fits a source that isn't a crisp point: a light seen through thin haze or cloud, or possibly a moving or high-altitude source. The flag alone can't separate an aircraft from a boat under haze. It does mean the light belongs to the same class as a likely boat seen the same night. That weighs slightly toward caution, but it isn't decisive.


## Update, 14 Dec (late): could the pings have picked this dot out on their own?
This is the look-elsewhere question. On the 7 Mar image there are **15 distinct bright sources** in the open sea within 300 km that are at least as bright as the candidate. (The 23 dots merge to 15 once dots within 10 km of each other are combined.) The radar fix, a top speed of 500–520 kt and the ping-fitted 19:41 positions only narrow the 18:55 position to a lens of about 500,000 km². **All 15 sources fall inside it.**

We then repeated the "force the path through the light" test from above for **every one of the 15 sources**. Script: [scripts/suomi_light_lookelsewhere.py](../scripts/suomi_light_lookelsewhere.py).
- The candidate light fits with best χ² 6.5 (great circle) and 7.0 (constant track).
- **13 of the other 14 sources fit about as well** (within ~1 χ² unit) in at least one of the two route types. Only the source at 3.50°N 94.21°E fits clearly worse in both. The sampler's own run-to-run noise is about ±1 χ² unit, so smaller differences aren't meaningful.
- Those alternative paths end anywhere from **~36°S to ~39°S** on the 7th arc, plus a few at 25–27°S.

**What this means:** the Inmarsat data can't tell the candidate apart from the other bright dots in the scene. What singles it out is the specific route the authors modelled: the 18:22 offset turn and a turn to 186° at 18:36–18:40. So the strength of the claim depends on how independently that route was fixed before the light was found. That's a question for Ulich and Bodin, not a flaw we can show. Their offset-turn route may have strong independent reasons we haven't seen in the invite-only report.


## Update, 14 Dec (evening): what detection standard did the 2014–17 sonar search use?
Fredrik Bodin replied to our X thread. He said the seabed search was set up for about 2 m³ objects on an AF447-like assumption, and that a fast, violent end would leave smaller pieces, so the area should be searched again. We checked the ATSB's final report, [The Operational Search for MH370](https://www.atsb.gov.au/sites/default/files/media/5773565/operational-search-for-mh370_final_3oct2017.pdf) (3 Oct 2017):

- **The 2 m³ figure is correct, but the reasoning differs.** The tender required "a feature detection capability, or resolution, of two cubic metres", chosen because "this is the size of the core of B777 engines which are very robust and likely to survive a high energy impact relatively intact, as they did in the case of AF447" (report p. 53). Bidders also had to prove in a deep-water test that they "would reliably detect targets of two cubic metres". So the target was the engine cores, picked *because* they survive violent impacts. It was not an assumption that the whole wreck would stay large.
- **Confidence of detection** (report pp. 94–95, Figure 73), over the whole searched area: **97.4%** high-confidence coverage (>95% chance of detection), **2.1%** lower-confidence (about 70%, range 50–90%), **0.5%** data gaps (0%). For the "Indicative Search Area" band (out to 27.5 NM NW and 25 NM SE of the arc), which includes ~37.4°S: 98.7% / 1.1% / 0.2%.
- That works out to an overall chance of detection inside the searched area of roughly **94% or more**, *if* a 2 m³ engine core survived. That's our estimate from the ATSB categories.

**What this means for the 37°S scenario:** a blanket re-search isn't well supported by the detection standard alone. The strongest targets are (1) the lower-confidence patches and data gaps, (2) ground further than ~25 NM from the arc, and (3) the open question of whether the engine cores really stay at 2 m³ or larger in a near-sonic impact. Point 3 is the real crux of Bodin's argument and would be worth checking against high-speed accident records. Next step for layer 4: map ATSB's lower-confidence and gap polygons, if published, so coverage becomes probability of detection.

## Next steps
1. ~~Re-measure the pixel~~ (done, see update above). Look-elsewhere fit test also done (see above).
2. ~~VIIRS Boat Detection check~~ (done, see update above).
3. In layer 5, carry two weighted scenarios (34.5°S and 37.4°S) rather than one.
