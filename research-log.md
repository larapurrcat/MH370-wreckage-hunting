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

## 2026-12-12 (night): layer 4, what the 2014–17 sonar covered

**Done**
- Found a machine-readable source for search coverage: Geoscience Australia's **AusSeabed web feature service** publishes the Phase 2 sonar footprints as polygons (CC-BY 4.0). The detailed side-scan layer covers **103,967 km²** in 6,758 pieces. The DHJ and Go Phoenix SAS layers are only coarse boxes, so they're shown but not counted.
- [Notebook 03](notebooks/03_search_coverage_gaps.ipynb): downloads the footprints and the Phase 1 150 m bathymetry, rebuilds the 7th arc, measures coverage in ±25 NM and ±40 NM bands, finds gaps inside the searched area, and checks depth and slope at each gap and hotspot. Outputs in [data/layer4/](data/layer4/) and three new figures.

**Findings**
- **South of ~35.2°S the public record is dense.** 85–100% of the ±25 NM band has sonar data from 39°S to 35.2°S.
- **Gaps inside the searched area:** 134 gaps over 0.05 km², about 1,400 km² in total (about 840 km² of it within ±25 NM). The largest near the hotspots are two long strips north-west of the arc at 34.4–34.8°S (≈365 km² centred 34.59°S 92.99°E, and ≈68 km² at 34.53°S 93.24°E). They look like strips between sonar passes on fairly flat seafloor (~1–3° slope), so they're a coverage-pattern gap, not a terrain gap.
- **North of ~34.7°S the public coverage stops** (under 25% of the band, falling to ~3% by 34°S). That's where the UGIB point, our constant-track end point and Iannello's unscanned patch sit. It was searched by Ocean Infinity in 2018 and 2025–26, but **those coverage maps aren't public**. Even GA couldn't access OI's 2018 data for its 2022 review.
- Iannello's unscanned patch (34.53°S 93.84°E) sits on **~22° slopes** in our 500 m slope grid, about nine times the typical slope in covered ground (median ~2.4°). This supports the idea that steep terrain is where AUV coverage is most likely to be thin.
- Gaps overall sit on slightly steeper ground than covered seafloor (90th percentile slope 9.3° vs 7.0°).

**What this means**
- Layer 4 can't say "unsearched" for the region that matters most until we have OI's coverage footprints. Requesting them is now the top data task. See [docs/restricted-data.md](docs/restricted-data.md).
- Every result is a **probability region or candidate area**. "Found" needs a sonar contact confirmed visually on the seabed and identified as 9M-MRO; see the new section in [contract-terms.md](docs/contract-terms.md).

**Next**
1. Ask Ocean Infinity and Malaysia's MOT for coverage footprints (template in restricted-data.md).
2. Layer 3 (debris drift) and layer 2 (end-of-flight band), which don't depend on that request.
3. Layer 5: combine layers 1–4 and rank patches, treating "no public data" as unknown, not as searched.

## 2026-12-14: outreach for the coverage outlines, and a new public lead

**Done**
- Wrote a tailored request for each holder of the 2018 and 2025–26 coverage information: Seabed 2030, Ocean Infinity (enquiry form, press email, LinkedIn pointers), the independent analysts' blogs (Victor Iannello, Richard Godfrey), Malaysia's Ministry of Transport, and Prof. Simon Maskell for feedback on the method. The ask everywhere is outlines only, never sonar imagery.

**Findings**
- In July 2018 Ocean Infinity announced it was donating the ~120,000 km² of data from its 2018 MH370 search to the Nippon Foundation-GEBCO Seabed 2030 project ([ECO Magazine](https://ecomagazine.com/news/industry/ocean-infinity-donates-data-from-malaysian-airliner-search-to-seabed-2030/)). If that data is in the GEBCO grid, the GEBCO Type Identifier (TID) grid may show the 2018 coverage outline from public data. This is unverified so far. See row 1b in [docs/restricted-data.md](docs/restricted-data.md).
- Ocean Infinity's spokesperson has said formal communications about the search come through the Malaysian government, so requests to OI staff ask for a pointer, not data.

**Next**
1. Send the requests (Lara) and log replies here.
2. Check the GEBCO TID grid over 25–35°S along the 7th arc for a survey-shaped footprint (needs download access to GEBCO).
3. Layer 3 (debris drift) carries on in parallel.

## 2026-12-14: checking the "satellite light" claim

**Done**
- Read Iannello's 13 Dec post on the Ulich–Bodin "Candidate Suomi Light" (VIIRS night image, 18:55:37 UTC, 5.37°N 94.13°E) and the press around it. Full write-up: [docs/suomi-light-assessment.md](docs/suomi-light-assessment.md).
- New script [scripts/suomi_light_test.py](scripts/suomi_light_test.py) forces our notebook 02 paths through the light. Figure: [figures/mh370_suomi_light_test.png](figures/mh370_suomi_light_test.png).
- Checked open archives: NOAA's public AWS copy of the DNB data starts 20 Apr 2014, so the March images need a NASA Earthdata login.

**Findings**
- Paths through the light end at **36.3–37.6°S** (89.9–90.6°E), matching the authors' ~37.4°S from independent code. The Inmarsat fit is equally good either way (χ² 6.4–6.9), so the light, not the pings, decides between 34.5°S and ~37°S.
- That area is **99–100% covered** in the public 2014–17 sonar within ±25 NM. If the light was MH370, the wreck is in a long glide zone, in a few small gaps 37–58 km SE of the arc (largest ≈100 km² at 37.48°S 90.12°E), or was missed in existing data.
- Caution: a re-check reportedly finds a similar speck in ~1 in 6 patches of nearby sea, and unlit boats aren't ruled out. Logged as a competing hypothesis, not a result.

**Next**
1. Get the 2, 6 and 7 Mar DNB granules and re-measure the light and the background.
2. Check the VIIRS Boat Detection catalogue for the spot.
3. Carry 34.5°S and 37.4°S as two weighted scenarios in layer 5.

## 2026-12-14 (evening): measured the satellite light in NASA's raw data

**Done**
- Downloaded the VIIRS Day/Night Band files for 6, 7 and 8 March 2014 (NASA LAADS, Earthdata login via Lara's browser). New scripts: [viirs_light_measure.py](scripts/viirs_light_measure.py) and [viirs_light_figure.py](scripts/viirs_light_figure.py). Figure: [mh370_viirs_three_nights.png](figures/mh370_viirs_three_nights.png).

**Findings**
- The light reproduces exactly: 0.989 nW/cm²/sr, 0.737 above background, 11.3σ, at 5.36855°N 94.12915°E.
- Nothing is there on 6 or 8 March (1.9σ and 2.2σ), so it isn't a fixed light.
- On the same pass, 23 dots at least as bright sit in the open sea within 300 km (about one per 11,000 km²). The light is real but not unique. Its weight depends on how tightly the pings alone fix the 18:55 position.

**Next**
1. Count the bright dots inside the 18:55 zone allowed by the pings alone (notebook 02 extended backwards).
2. VIIRS Boat Detection catalogue check (needs an EOG account).

## 2026-12-14 (late): NOAA/EOG boat-detection check

**Findings**
- EOG's automated VIIRS Boat Detection independently flagged the 18:55:37 light (5.3686°N 94.1296°E) but rated it **QF 3 "blurry"** (sharpness 0.30, below the 0.4 threshold), not a clean boat.
- The authors' "probable fishing vessel" 73 km south gets the same flag and nearly identical numbers. Sharp, typical boats in the scene get QF 1.
- No detections within 30 km on 6 or 8 March. A recurring boat or structure sits about 60 km NW on all three nights.
- Net effect: the light is confirmed as real, but it falls in the same class as a likely boat seen that night. Details in [docs/suomi-light-assessment.md](docs/suomi-light-assessment.md).

## 2026-12-14 (late): look-elsewhere test for the satellite light

**Findings**
- The 23 bright dots in the 7 Mar scene merge into 15 distinct sources. All 15 are reachable at 18:55 given the radar fix and the ping-fitted paths.
- When we force ping-fitted paths through each one, 13 of the other 14 fit about as well as the candidate (χ² within ~1). Their end points span ~36–39°S.
- So the pings alone don't single out the candidate light. Its weight rests on the authors' specific route (offset turn, then 186° from 18:36–18:40). Script: [suomi_light_lookelsewhere.py](scripts/suomi_light_lookelsewhere.py).

**Next**
- Share these results with Victor Iannello, Bobby Ulich and Fredrik Bodin (blog comment), and publicly (X). Lara posts.

- 14 Dec 2026: Lara shared the satellite-light results publicly on X (quote of Iannello's post), linking [docs/satellite-light-explained.md](docs/satellite-light-explained.md).

## 2026-12-14 (evening): sonar detection standard, prompted by Fredrik Bodin
- The ATSB final report confirms a 2 m³ detection spec, chosen to match B777 engine cores that survive high-energy impacts. Detection confidence over the searched area: 97.4% high (>95%), 2.1% lower (~70%), 0.5% gaps. Indicative band: 98.7 / 1.1 / 0.2%. Details in [docs/suomi-light-assessment.md](docs/suomi-light-assessment.md).
- Next: turn layer 4 coverage into probability of detection, and check how big engine cores stay in near-sonic impacts.
