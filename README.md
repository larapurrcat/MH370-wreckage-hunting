# MH370 wreckage hunting with open data

**Rebuilding the search for Malaysia Airlines flight MH370 using only public data, one evidence layer at a time.**

On 8 March 2014 MH370 disappeared from radar. Seven automatic handshakes with an Inmarsat satellite are the only record of where it went. Twelve years and about 240,000 km² of seafloor searching later, the wreck still hasn't been found. In December 2026 Ocean Infinity resumed its search in the southern Indian Ocean.

This project doesn't claim to have found MH370. It's an open, reproducible attempt to understand the evidence the way investigators do, and to build an independent probability map that anyone can check.

![The seven handshake rings](figures/mh370_arcs.png)

## The approach: five evidence layers

| Layer | Question | Status |
|---|---|---|
| 0. Satellite pings | What do the timing (BTO) and Doppler (BFO) data say? | ✅ [notebook 01](notebooks/01_satellite_pings.ipynb) |
| 1. Flight-path fit | Which autopilot paths fit all seven pings, and where do they end? | ✅ [notebook 02](notebooks/02_flight_path_fit.ipynb) |
| 2. End of flight | How far from the 7th arc could the plane have come down? | ⏳ |
| 3. Debris drift | Where do ocean drifters starting on the arc wash up, compared with the real debris? | ⏳ |
| 4. Searched coverage | Which parts of the arc have already been scanned, and where are the gaps? | ✅ public 2014–17 part: [notebook 03](notebooks/03_search_coverage_gaps.ipynb) |
| 5. Combined map | One probability map compared with Ocean Infinity's current zone | ⏳ |

Each notebook runs in Google Colab with no installation. Click the badge at the top of the notebook.

| Notebook | Run it |
|---|---|
| 01 · Satellite pings | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/larapurrcat/MH370-wreckage-hunting/blob/main/notebooks/01_satellite_pings.ipynb) |
| 02 · Flight-path fit | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/larapurrcat/MH370-wreckage-hunting/blob/main/notebooks/02_flight_path_fit.ipynb) |
| 03 · Search coverage gaps | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/larapurrcat/MH370-wreckage-hunting/blob/main/notebooks/03_search_coverage_gaps.ipynb) |


## Findings so far

**Notebook 01.** From the raw Inmarsat log we reproduce Inmarsat's timing calibration to within 72 µs (about 11 km). The 7th arc crosses 35°S at 92.9°E. The Doppler model predicts the parked aircraft's 88 Hz exactly, and it shows that only a southbound aircraft fits the 252 Hz measured at 00:11 UTC. The method is the same as the radial-velocity method used to find exoplanets.

![Doppler evidence](figures/mh370_doppler.png)

**Notebook 02.** Paths that fit all seven pings split by autopilot mode:
- constant true track ends near **34.5°S 93.6°E**, inside Ocean Infinity's current zone
- great circle ends near **38°S 88.7°E**, the area concentrated on by the 2014–17 search

The pings alone can't choose between them. The other layers have to. The constant-true-track result lands about 30 km from the independent UGIB estimate (34.23°S 93.78°E).

![Layer 1 end points](figures/mh370_layer1_endpoints.png)

Limitations: no winds, a constant ground speed, no fuel model and no turns after 19:41 UTC. See each notebook for details.

**Notebook 03 (layer 4).** Using Geoscience Australia's public sonar footprints, 85–100% of the seafloor within ±25 NM of the 7th arc has 2014–17 sonar data between 39°S and 35.2°S. Inside that area there are 134 gaps (over 0.05 km²) adding up to about 1,400 km². The public record then thins out sharply north of ~34.7°S, exactly where most hotspots sit, because that stretch was searched by Ocean Infinity in 2018 and 2025–26 and its coverage isn't public. Layer 4 therefore gives two outputs: a [ranked gap list](data/layer4/gaps_in_2014_17_coverage.csv), and a clear ask for OI's coverage footprints ([how to request it](docs/restricted-data.md)).

![Layer 4 coverage](figures/mh370_layer4_coverage.png)

See the [research log](research-log.md) for dated progress notes, [contract terms](docs/contract-terms.md) for the Ocean Infinity deal, and [data sources](docs/data-sources.md) for every dataset we use or plan to use, including the rare ones.

## Data and sources

- Inmarsat signalling log (released by Malaysia, May 2014). CSV extraction by [davetaz/mh370-data](https://github.com/davetaz/mh370-data) (MIT), copied in `data/`.
- Satellite ephemeris, BTO/BFO calibration and frequency terms: Ashton, Bruce, Colledge & Dickinson (2015), *The Search for MH370*, Journal of Navigation 68(1), open access.
- Method reference: Davey et al. (2016), *Bayesian Methods in the Search for MH370*, DST Group / Springer, open access.
- Seafloor search data, for upcoming layer 4: [Geoscience Australia MH370 data release](https://www.ga.gov.au/about/projects/marine/mh370-data-release).

## A note on responsibility

239 people were on board. This work stays careful, transparent and reproducible, avoids sensational claims, and would share any meaningful result with the search team and the independent analyst community before publicising it.

## License

Code: MIT. Data files keep their original licenses (see `data/`).


## Latest: did a satellite see MH370? (14 Dec 2026)
A plain-language look at the new Ulich–Bodin satellite-light hypothesis and what we added to it: [docs/satellite-light-explained.md](docs/satellite-light-explained.md). Technical version: [docs/suomi-light-assessment.md](docs/suomi-light-assessment.md).
