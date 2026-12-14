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

## Next steps
1. Download the three DNB granules (Earthdata login) and re-measure the pixel, its noise and how often the surrounding sea throws up a speck as bright.
2. Check the EOG VIIRS Boat Detection catalogue for 6–8 Mar 2014 near 5.37°N 94.13°E.
3. In layer 5, carry two weighted scenarios (34.5°S and 37.4°S) rather than one.
