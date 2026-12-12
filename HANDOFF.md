# MH370 wreckage hunting: project handoff (as of 12 Dec 2026)

**Goal:** a serious, open-data attempt to narrow down where MH370's wreck lies, and to share any strong result with Ocean Infinity, the Malaysian Ministry of Transport and the independent analyst community. Never claim "found". Be careful and transparent, and remember the families.

**Home:** https://github.com/larapurrcat/MH370-wreckage-hunting (public). Every milestone and meaningful finding gets pushed there and logged in `research-log.md`.

## Where things stand
- **Notebook 01, satellite pings:** rebuilt the 7 BTO rings and the BFO Doppler model from the raw Inmarsat log. Calibration matches Inmarsat within 72 µs (~11 km), and the parked-aircraft BFO is reproduced exactly (88 Hz). Only southbound paths fit. The 7th arc crosses 35°S at 92.9°E.
- **Notebook 02, flight-path fit:** a 300k-path Monte Carlo (no winds yet). Constant true track ends at **34.5°S 93.6°E**, about 30 km from the UGIB estimate (34.23°S 93.78°E) and inside Ocean Infinity's zone. Great circle ends at **38°S 88.7°E**, which was searched in 2014–17.
- **Notebook 03, search coverage (layer 4):** public GA sonar footprints from the AusSeabed WFS. ±25 NM band is 85–100% covered from 39°S to 35.2°S; 134 internal gaps (~1,400 km²), biggest near hotspots are strips at 34.4–34.8°S NW of the arc (365 and 68 km²). Public coverage stops north of ~34.7°S, which is OI 2018/2025–26 territory (coverage not public).
- All notebooks open in Colab from the README badges. The cloud environment now allows warehouse.ausseabed.gov.au and files.ausseabed.gov.au.

## Contract (details in docs/contract-terms.md)
Malaysia ↔ Ocean Infinity, **no find, no fee**, flat **US$70M** only if *the wreckage* is found. It covers a ~15,000 km² zone (~33–36°S on the 7th arc), with **7,428.54 km² left** as of June 2026. Extended to **30 Jun 2027**. The current phase started 6 Dec 2026 (*Armada 86-05*, HUGIN AUVs, ~60 days, Nov–Apr weather window). There's no reward for third parties. The 2018 deal was tiered ($20M/30M/50M/70M by area) and ran 90 days.

## Next steps (target-oriented)
1. **Layer 3, debris drift:** NOAA drifters + OceanParcels, fitted to the 27+ debris finds, plus the barnacle-isotope constraint (Al-Qattan 2023).
2. **Layer 4 follow-up:** request OI 2018/2025–26 coverage footprints from Ocean Infinity and Malaysia's MOT (docs/restricted-data.md has a template). Lara offered to do the outreach herself.
3. **Layer 2, end of flight:** band width either side of the arc (Iannello & Ulich 2024).
4. **Layer 5, combined map:** rank patches inside and outside OI's remaining area, write it up, archive on Zenodo, share.
5. Upgrade notebook 02 with ERA5 winds and a fuel model.

## Key resources
See docs/data-sources.md. The highlights: GA sonar data, NOAA Global Drifter Program, CSIRO drift reports, barnacle paper (doi:10.1029/2023AV000915), Kadri 2024 hydroacoustics (Sci. Rep.), Iannello's blog (mh370.radiantphysics.com), DSTG Bayesian book, Ashton 2015.

## Working notes
- Lara is learning: explain with analogies (radial velocity ↔ BFO, standard star ↔ gate calibration), think in systems/layers, and give visual outputs she can reuse creatively.
- The Claude GitHub app can push to Lara's repos but can't create new ones. She creates empty repos when needed.
