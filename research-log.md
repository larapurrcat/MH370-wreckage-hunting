# Research log

A dated record of what was done, what was learned and what comes next.

## 2026-12-12: project start

**Context**
- Ocean Infinity resumed its MH370 search on 6 Dec 2026 with the vessel *Armada 86-05* and HUGIN AUVs (HiSAS sonar, about 1.8 km swath). It runs intermittently for 60 days.
- Contract: Malaysia pays Ocean Infinity US$70M on a "no find, no fee" basis, only if *the wreckage* is located. It covers a ~15,000 km² zone (about 7,400 km² still unsearched as of June 2026) and runs to 30 June 2027. No reward is offered to third parties. ([IBTimes](https://www.ibtimes.co.uk/malaysia-resumes-mh370-wreckage-search-1837033), [AeroCorner](https://aerocorner.com/news/mh370-search-resumes-ocean-infinity-armada-86-05/))
- The current zone is roughly 33–36°S along the 7th arc. Nearby hotspots: Blelly-Marchand (~35.7°S 93°E), Turner (34.2°S 93.2°E), Broken Ridge (32.5°S 96.5°E), Godfrey WSPR (29.128°S 99.934°E). ([Changing Times](https://changingtimes.substack.com/p/ocean-infinity-resumes-its-search))
- Already searched: ~120,000 km² (2014–17), ~112,000 km² (OI 2018), ~7,600 km² (OI 2025–26).
- Inspiration: [byrohan/Vetamore](https://github.com/byrohan/Vetamore) identified the SS *Vedamore* wreck from open Irish sonar data. That was an *identification* problem (the wreck was already in the data). MH370 is a *discovery* problem in ~4 km deep water.

**Done**
- Notebook 01: rebuilt the BTO rings and the BFO Doppler model from the raw Inmarsat log. Bias reproduced within 72 µs. Parked-aircraft BFO predicted at 88 Hz vs 88 Hz measured. Only southbound paths fit 252 Hz at 00:11.
- Notebook 02: flight-path fit (simple SMC, no winds). Constant true track ends ~34.5°S 93.6°E; great circle ends ~38°S 88.7°E.

**Next**
- Layer 4: map the coverage and gaps of the public 2014–17 sonar data (Geoscience Australia).

## 2026-12-12 (evening): contract terms and data deep dive

**Done**
- [docs/contract-terms.md](docs/contract-terms.md): current contract (US$70M flat, no find no fee, ~15,000 km², extended to 30 Jun 2027, 7,428.54 km² remaining), compared with the tiered 2018 deal.
- [docs/data-sources.md](docs/data-sources.md): core and rare datasets by layer, including barnacle geochemistry (Al-Qattan 2023), CTBTO hydroacoustics (Kadri 2024), NOAA drifters, the CAPTION vessel tracker and GA sonar for coverage gaps.

**Findings**
- Our constant-true-track fit (notebook 02, **34.5°S 93.6°E**) lands about 30 km from the UGIB last estimated position (**34.23°S 93.78°E**), which is the centre of Ocean Infinity's current zone. Independent methods agreeing is a good sign, though both rest on the same satellite data.
- The least-used evidence is **debris drift backed by real drifter data and barnacle isotopes**, because it doesn't depend on the satellite data.

**Next (target-oriented order)**
1. Layer 3: back-track drift with NOAA drifters + OceanParcels, constrained by the 27+ debris finds.
2. Layer 4: build a coverage map (GA 2014–17 + 2018/2025–26 proxies) and list the unsearched or poorly scanned patches.
3. Layer 2: end-of-flight band width from Iannello & Ulich 2024.
4. Layer 5: combine everything and rank patches inside and outside OI's remaining area.
