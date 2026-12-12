# Restricted data: who holds it and how to ask

*Compiled 2026-12-12. This project only uses public data or data its owners let us use. We never get around logins, paywalls or access controls, and we never use leaked data. Each item below is something worth asking for through the proper channel.*

The single biggest blind spot for layer 4 is that **everything north of about 34.7°S on the 7th arc was searched by Ocean Infinity (2018 and 2025–26), and none of that coverage is public.** Even Geoscience Australia couldn't access the 2018 data when the ATSB asked it to re-review the search area in 2022 ([ATSB/GA data review 2022](https://atsb.gov.au/sites/default/files/2024-02/mh370-data-review-2022-final-report-v2.pdf)).

| Priority | Dataset | Who holds it | What it would add | How to ask |
|---|---|---|---|---|
| 1 | **Coverage footprints** (not raw sonar) of OI's 2018 search (~112,000 km²) and 2025–26 phases (~7,600 km² + current phase) | Ocean Infinity; the 2025 contract is with the Government of Malaysia, Ministry of Transport (MOT) | Turns our "no public data" region into "searched / gap / not searched". This is the one item that changes layer 4 the most | Email Ocean Infinity's press/communications contact via [oceaninfinity.com](https://oceaninfinity.com) and Malaysia's MOT (Bahagian Komunikasi Korporat, [mot.gov.my](https://www.mot.gov.my)). Ask only for footprint polygons or a coverage map, not raw data, framed as independent research to be shared back with them first |
| 2 | **Gap and holiday list from OI's own QC** (areas they flagged as low confidence or re-run) | Ocean Infinity | Tells us which "covered" patches are weak, so layer 5 doesn't treat them as cleared | Same request as above, as a follow-up question |
| 3 | **ATSB contact/target list** from 2014–17 and the 2022 GA review (11 new contacts, 3 possibly man-made; no coordinates published) | ATSB (Canberra) | Lets us check whether any contact sits inside our layer 5 candidate areas | ATSB enquiries via [atsb.gov.au/contact](https://www.atsb.gov.au/about-atsb/contact-us). If refused, a request under Australia's *Freedom of Information Act 1982* to the ATSB FOI officer |
| 4 | **CTBTO hydroacoustic data** (Cape Leeuwin HA01 station, 7–8 Mar 2014) | CTBTO Preparatory Commission | Independent timing/bearing constraint on the impact (Kadri et al. 2024) | Apply to the [virtual Data Exploitation Centre (vDEC)](https://www.ctbto.org/resources/for-researchers-experts). It's for researchers at an institution, so a partner academic would normally sponsor the application |
| 5 | **Full-resolution Phase 2 sonar imagery (10 cm SAS, 1 m SSS)** | Public, Geoscience Australia | Lets us check data quality inside the gaps we found | No request needed. Several TB on [data.gov.au](https://data.gov.au/data/dataset/ad14d401-a284-4042-8f60-74989c736b5f); GA client services (clientservices@ga.gov.au) can advise on bulk access |
| 6 | **Inmarsat raw SU logs beyond the published CSV** | Inmarsat / Malaysian MOT | Not needed now; the published log already supports notebooks 01–02 | Not worth asking yet |

## A short, honest request template

> Hello, I'm an independent researcher running an open, reproducible analysis of the MH370 search ([github.com/larapurrcat/MH370-wreckage-hunting](https://github.com/larapurrcat/MH370-wreckage-hunting)). We've mapped the public 2014–17 sonar coverage from Geoscience Australia and found where it has gaps. North of about 34.7°S we have no coverage information, because that area was searched by Ocean Infinity. Would you be willing to share the **coverage footprints** (outlines only) of the 2018 and 2025–26 searches, or a coverage map, so we don't point anyone at ground that has already been checked? We will share our results with you before publishing anything, and will credit the data as you wish.

Keep it short, ask for the smallest thing (outlines, not raw sonar), and offer something back (our gap list and probability map).
