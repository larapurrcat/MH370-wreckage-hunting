# Data sources: the core set and the rare ones

*Compiled 2026-12-12. Grouped by evidence layer, with the rare or under-used items marked ⭐. For each source, "why it matters" says what it could add to the location estimate.*

## Layer 0–1: satellite data and flight path

| Source | What it is | Why it matters |
|---|---|---|
| [Inmarsat signalling log (CSV)](https://github.com/davetaz/mh370-data) | Raw BTO/BFO log released by Malaysia in May 2014 | The core measurements. Already used in notebooks 01–02 |
| [Ashton et al. 2015, *The Search for MH370*, J. Navigation](https://cambridge.org/core/services/aop-cambridge-core/content/view/S037346331400068X) | Inmarsat's own model: satellite ephemeris, bias values, frequency terms | All our calibration constants come from here |
| [Davey et al. 2016, *Bayesian Methods in the Search for MH370*](https://doi.org/10.1007/978-981-10-0379-0) (open access) | DSTG's official probability model | The gold standard to compare our layer 1 against |
| ⭐ [Iannello & Ulich 2024, *Final two MH370 communications suggest controlled eastward descent*, J. Navigation](https://resolve-he.cambridge.org/core/journals/journal-of-navigation/article/final-two-mh370-communications-suggest-controlled-eastward-descent/3B8A244FB86B058D36A406BE6EB17345) | Peer-reviewed reanalysis of the 00:19 BFOs | Directly drives layer 2 (end of flight) |
| ⭐ UGIB 2020 report (Ulich, Godfrey, Iannello, Banks) | Integrated path reconstruction. Last estimated position **34.23°S 93.78°E** | Our constant-true-track fit (34.5°S 93.6°E) lands about 30 km from it. Summary: [AirlineRatings](https://www.airlineratings.com/articles/new-search-areas-mh370-world-experts) |
| ⭐ [ERA5 reanalysis winds (Copernicus CDS)](https://cds.climate.copernicus.eu/) | Hourly winds at flight levels for 7–8 Mar 2014 | The biggest upgrade for notebook 02, turning ground speed into airspeed |
| [ATSB, *The Operational Search for MH370* (final report, Oct 2017)](https://www.atsb.gov.au/mh370/) | Official summary of search areas, methods and probability | Defines what was searched in 2014–17 |
| Malaysian Safety Investigation Report (July 2018) | Official investigation: radar, maintenance, cargo, debris | Context. The last radar fix constrains the start of layer 1 |

## Layer 2: end of flight
| Source | Why it matters |
|---|---|
| Iannello & Ulich 2024 (above) | The case for a controlled descent, which allows a wider search band |
| ⭐ [IG improved drift model and search recommendations (2023)](https://mh370.radiantphysics.com/?p=1644) | Glide scenarios of up to ~70 NM after fuel exhaustion |
| ATSB/DSTG end-of-flight simulations (in the 2017 ATSB report) | The official uncontrolled-descent case, within about 25 NM of the arc |

## Layer 3: debris drift (the most under-exploited evidence)
| Source | Why it matters |
|---|---|
| [ATSB debris and drift page](https://www.atsb.gov.au/node/2276) and [Search and debris update, Aug 2017](https://www.atsb.gov.au/sites/default/files/media/5773389/ae-2014-054_mh370-search-and-debris-update_aug2017.pdf) | The official catalogue of 27+ pieces, each with a find date and location. **These are the observations to fit** |
| [CSIRO drift reports, Griffin et al.](https://www.atsb.gov.au/node/202) | Professional drift modelling. Favoured ~35°S |
| ⭐ [CSIRO 2017: satellite images of possible floating debris](https://www.csiro.au/en/news/all/articles/2017/august/satellite-images-add-to-weight-of-evidence-locating-missing-mh370) | French Pléiades images (23 Mar 2014) of possible man-made objects, which they back-tracked to ~35.6°S 92.8°E |
| ⭐⭐ [Al-Qattan et al. 2023, barnacle shell geochemistry, *AGU Advances*](https://doi.org/10.1029/2023AV000915) | Oxygen isotopes in the barnacles on the flaperon record the water temperature along its drift. They suggest older barnacles could pin down the crash latitude. **Few people have followed up on this** |
| ⭐ [NOAA Global Drifter Program](https://www.aoml.noaa.gov/phod/gdp/) | Thousands of real buoy tracks in the Indian Ocean. Lets us test "if it started at X°S, does it reach Réunion by July 2015?" using real data, not just models |
| ⭐ [OceanParcels](https://oceanparcels.org/) + [Copernicus Marine currents](https://marine.copernicus.eu/) | Open-source Python particle tracking with free ocean-current fields. This is the tool for layer 3 |

## Layer 4: what's already been searched
| Source | Why it matters |
|---|---|
| [Geoscience Australia MH370 data release](https://www.ga.gov.au/about/projects/marine/mh370-data-release) | Phase 1 bathymetry and Phase 2 sonar from 2014–17 |
| [Phase 2 5 m sonar images on data.gov.au](https://data.gov.au/data/dataset/43e4a1c9-4c9e-4b37-b625-dd535059eb05) and [raw/processed data](https://data.gov.au/data/dataset/ad14d401-a284-4042-8f60-74989c736b5f) | Lets us map **coverage gaps** and low-quality patches (steep terrain, sonar shadows) that might hide wreckage. Some analysts argue these areas deserve a rescan |
| ⭐ [MH370-CAPTION vessel tracking](https://mh370-caption.net/) | Families' group site tracking OI vessels with KMZ updates. Ship tracks are a proxy for 2025–26 AUV coverage |
| ⭐ [Victor Iannello's blog](https://mh370.radiantphysics.com/) | The main independent-analyst hub. Posts and comments contain current coverage maps and unscanned patches (e.g. ~30 km² near 34.53°S 93.84°E) |
| [GEBCO global bathymetry](https://www.gebco.net/) | Seafloor terrain for the whole arc, used to rate how hard each patch is to search |
| ⭐ **[AusSeabed web feature service](https://warehouse.ausseabed.gov.au/geoserver/wfs?request=GetCapabilities)** (used in notebook 03) | Machine-readable **footprints** of the Phase 2 sonar (`MH370_Phase_2_Sonar_Imagery_…_Deep_Tow__SSS__5m` is the detailed one; DHJ and Go Phoenix SAS are coarse boxes) and Phase 1 bathymetry/backscatter. CC-BY 4.0. Much easier than downloading terabytes of imagery |
| ⭐ [MH370 Phase 1 150 m bathymetry, Cloud-Optimised GeoTIFF](https://files.ausseabed.gov.au/survey/Southern%20Indian%20Ocean%20(MH370)%20Bathymetry%202017%20150m.zip) | 200 MB zip; notebook 03 reads it remotely for depth and slope |
| ⭐⭐ [ATSB/GA MH370 data review 2022](https://atsb.gov.au/sites/default/files/2024-02/mh370-data-review-2022-final-report-v2.pdf) | GA re-checked the 2014–17 sonar near 33.18°S 95.3°E: 72.8 km² of holidays and low-confidence areas, 11 new contacts, "highly unlikely" a debris field is there. Notes GA could **not** access OI's 2018 data. A model for what our gap list should feed into |

## Unusual evidence channels
| Source | Status |
|---|---|
| ⭐⭐ [Kadri et al. 2024, *Scientific Reports*: hydroacoustic signals from aircraft impacts](https://nature.com/articles/s41598-024-60529-1.pdf) | CTBTO hydrophones (Cape Leeuwin) picked up crashes more than 3,000 km away. Only one weak candidate signal exists for MH370, and they propose calibration experiments on the 7th arc. Raw CTBTO data is available through the [vDEC programme](https://www.ctbto.org/resources/for-researchers-experts) for approved researchers. See also [CTBTO SnT 2025 poster](https://conferences.ctbto.org/event/30/contributions/5606/) |
| WSPR radio-propagation analysis (Godfrey) | Points to 29.128°S 99.934°E. **Treat with scepticism.** The method is disputed and the hotspot has moved several times |

## How these turn into a target
The strongest outsider contribution would **combine layers 3 and 4**: real drifter tracks plus the barnacle temperature record, weighted by the ~7,400 km² Ocean Infinity still has to search, plus the gaps in older coverage. That gives a ranked list of patches that is independent of the BFO-based analyses most hotspots rely on.

## Restricted sources
See [restricted-data.md](restricted-data.md) for datasets that aren't public, who holds them and how to ask for them properly.
