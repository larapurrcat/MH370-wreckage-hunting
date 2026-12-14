# Did a satellite see MH370? What we checked, and what we added

14 December 2026 · Lara

## The new idea in one minute

On 13 December 2026, two independent researchers, Bobby Ulich and Fredrik Bodin, published a striking idea on [Victor Iannello's blog](https://mh370.radiantphysics.com/2026/12/13/was-mh370-detected-by-an-earth-observation-satellite/). A weather satellite called Suomi NPP may have photographed MH370 at night, 33 minutes after the plane vanished from military radar.

The satellite carries a camera so sensitive it can see a single lit fishing boat from 830 km up. At 18:55 UTC on 7 March 2014, it recorded one faint dot of light over the sea north-west of Sumatra. The authors think it could be the lit logo on MH370's tail.

If they are right, the plane flew a slightly different route than most people assumed. That would move the likely crash site about 450 km along the search line, from near 34°S to near 37°S. The authors call this a hypothesis, not an identification.

The day after it was published, we tested it with open data. This page explains what we checked, what we added that was not in the original work, and what it means.

## What we checked: the dot is real

We downloaded NASA's original satellite files and measured the dot ourselves. Their numbers hold up.

| Check | What we found |
| --- | --- |
| Is the dot really there? | Yes. It is about 11 times brighter than the normal flicker of the dark sea around it, at the exact spot the authors gave (5.369°N 94.129°E). |
| Was it there the night before or after? | No. On 6 and 8 March that patch of sea is dark. So it is not an oil rig, a buoy or an anchored ship. |
| Does a path through the dot fit the satellite "pings"? | Yes. Our own flight model, built from scratch, sends a path through the dot to about 37°S, close to the authors' 37.4°S. |
| Is the timing possible? | Yes. The plane would have flown north-west, then turned south around 18:38 and reached the dot at a normal airliner speed. |

![The same patch of sea on three nights. Only 7 March shows the light.](../figures/mh370_viirs_three_nights.png)

The "pings" are the hourly handshakes between MH370 and an Inmarsat satellite. They are the main evidence for where the plane flew after radar lost it. Think of them as rings drawn on the map: the plane crossed each ring at a known time, but we don't know where on the ring.

## What we added: four new results

These four results were not in the original article. Each one was done the day after it came out, with free public data, and the code is open for anyone to repeat.

**1. The same image has many dots just as bright.** We scanned all open sea within 300 km of the dot. We counted 15 separate lights at least as bright, mostly fishing boats. The candidate is real, but it is not unusual.

**2. The pings fit those other dots just as well.** We forced our flight model through each of the 15 lights in turn. For 13 of the other 14, the paths fit the Inmarsat pings about as well as the path through the candidate. It's like a fingerprint that matches your suspect, but also matches 13 other people in the room. The pings alone can't pick this dot out. What picks it out is the specific route the authors chose, with a turn south at 18:36 to 18:40. So the key question for them is how that route was decided before the light was spotted.

**3. NOAA's own boat detector rates it "blurry".** NOAA and the Colorado School of Mines run an automatic system that finds lit boats in these same images. It did flag the dot, which confirms again that it is real. But it rated it "blurry", not a sharp boat light. A light 73 km to the south, which the authors themselves think is probably a fishing boat, gets the same "blurry" rating with almost identical numbers. A blurry light can come from haze, or from a moving or high-up source, so this doesn't rule a plane in or out.

**4. If the dot is MH370, the search map already says where to look.** Our earlier work mapped where sonar ships scanned the seabed in 2014 to 2017. Around 37°S, almost all of the seabed near the search line (99 to 100%) was already scanned. So if the plane is down there, it is either further from the line than expected, after a long glide, or in a few small unscanned gaps. The largest gap is about 100 km² at 37.48°S 90.12°E.

| Our addition | What it tells us |
| --- | --- |
| 15 equally bright dots nearby | The dot is real but not unique |
| 13 of 14 also fit the pings | The pings alone can't pick it out |
| NOAA rates it "blurry" | Same class as a likely boat seen that night |
| 37°S is already 99–100% scanned | Look at gaps and further from the line |

## What it means, and what comes next

The satellite dot is real, but it is not yet strong evidence that it was MH370. We are keeping it as a second possible scenario, near 37°S, next to the main one near 34°S where Ocean Infinity is searching now. We agree with Victor Iannello that Ocean Infinity should finish its current area first.

Our next steps:

1. Check whether the same satellite really can see MH370's aircraft on other nights. The authors say it did on 2 and 6 March. We can test those images the same way.
2. Use ocean drift, the path that washed-up debris took to Africa and Reunion, as an independent test of 34°S versus 37°S. Drift doesn't rely on the pings or on the satellite dot.
3. Rank the unscanned gaps and the areas further from the search line around 36 to 38°S, so they are ready if this scenario gains weight.

This project hasn't claimed a find. Its aim is to narrow down where the wreck lies, using only open data, and to share every result.

## Sources

- Victor Iannello, [Was MH370 Detected by an Earth Observation Satellite?](https://mh370.radiantphysics.com/2026/12/13/was-mh370-detected-by-an-earth-observation-satellite/), 13 Dec 2026
- NASA LAADS DAAC, [VIIRS Day/Night Band files VNP02DNB and VNP03DNB](https://ladsweb.modaps.eosdis.nasa.gov/search/order/2/VNP02DNB--5200)
- Earth Observation Group, [VIIRS Boat Detection](https://eogdata.mines.edu/products/vbd/)
- Our full technical write-up and code: [MH370-wreckage-hunting on GitHub](https://github.com/larapurrcat/MH370-wreckage-hunting/blob/main/docs/suomi-light-assessment.md)
