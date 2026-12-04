# Public Transport Demand and Service Gap Analysis: P-North Ward, Mumbai

Mumbai's buses carry millions of trips a day, but bus service is not spread evenly across the city. Some areas have a stop on almost every street, while in others thousands of people live far from any stop. This project asks a simple question: in one residential ward, where do the most people have the least bus service?

This project looks at where residents of one Mumbai ward have too little bus service for the number of people who live there. It uses the published bus timetable and Census 2011 population. It does not use made-up data, live bus positions or passenger counts.

![Service gap by prabhag, and suggested new stop areas, in P-North ward](docs/overview.png)

## Study area

**P-North ward** (the Malad area) is a mainly residential ward with 959,595 residents, split into 18 small areas called prabhags (16 of them densely populated).

I chose it by comparing wards on the same measure. Residents count as *underserved* if they have no bus stop within 500 m, or a stop but fewer than 10 scheduled bus trips per hour in the morning peak.

| Area | Residents | Underserved | No stop nearby | Stop but low frequency |
|---|---|---|---|---|
| Greater Mumbai | 12.44 million | 8.1% | 6.8% | 1.3% |
| **P-North** | 959,595 | **19.6%** | 15.3% | 4.2% |
| M-East | 814,543 | 22.1% | 21.9% | 0.3% |

P-North has the most underserved residents of all 24 wards (187,625, against 180,107 in M-East), and it has both kinds of gap: stops that are too far away, and too few buses where stops exist. M-East has a higher share, but almost all of its gap is missing stops. Which of the two comes first depends a little on the thresholds used (see `docs/METHOD.md`), so the app lets you switch to any ward and compare.

## The two questions

1. **Where is the gap?** A map and chart showing, area by area, where many residents (demand) have too little bus service (supply).
2. **Where should it be fixed first?** A ranking of the areas that need attention and ten suggested places for new stops.

## How the gap is measured

- **Demand** is the number of residents in each prabhag (Census 2011). Passenger counts are not available, so residents stand in for demand.
- **Supply** is the distance to the nearest bus stop and the number of scheduled trips per hour (08:00 to 10:00) within 500 m. A trip that passes several nearby stops is counted once.
- **Underserved** residents have no stop within 500 m, or a stop but fewer than 10 trips per peak hour.
- Residents are placed on a 100 m grid. Each prabhag's Census 2011 total is shared out in proportion to WorldPop's modelled population density, so parks, creeks and industrial land get few residents. The totals always equal the Census counts.

## Findings

- 187,625 residents of P-North (19.6%) are underserved, compared with 8.1% across Greater Mumbai.
- 146,888 of them have no stop within 500 m, and 40,737 have a stop but low frequency.
- Morning peak service near residents averages about 107 trips per hour, against about 151 across the city.
- The gap is concentrated: prabhags 49, 32 and 48 hold 42% of the ward's underserved residents. No prabhag has half or more of its residents underserved.
- Among the dense residential prabhags, the most residents with no stop nearby are in 48 (about 21,600), 42 (about 18,600) and 40 (about 17,900).
- Ten suggested new stop areas would bring about 98,500 residents within 500 m of a stop (67% of those with none). Eight of the ten are in dense residential prabhags (about 86,100 residents). The other two (about 12,400) are in the large, sparsely built-up prabhags 32 and 49, so they need checking on the ground.
- **How residents are placed matters.** If residents were spread evenly, P-North would show 27.3% underserved instead of 19.6%, and Greater Mumbai 10.9% instead of 8.1%. The earlier even-spread results were too high.

## Using the app

Choose a ward in the sidebar (P-North opens first). Page 1 shows where the gap is; page 2 shows where to fix it first. The search box above the map finds an address, a landmark, a bus stop name or pasted coordinates, and tells you how much bus service that spot gets.

## How to run

```bash
git clone https://github.com/RaginiGupta21/mumbai-passenger-mobility-intelligence.git
cd mumbai-passenger-mobility-intelligence
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python -m streamlit run app.py
```

The processed data is included, so the app starts straight away with only the small `requirements.txt`. To rebuild the data from the raw files (about two minutes), run the tests, or redraw the figure, install the extra libraries with `pip install -r requirements-dev.txt` and then run `python scripts/01_prepare_data.py`. To choose which ward opens first, change `STUDY_WARD` in `src/config.py`. To place residents evenly instead of using WorldPop, set `POP_METHOD = "even"` there.

## Data

| Data | Source | Licence |
|---|---|---|
| Bus timetable (BEST, TMT, KDMT, VVMT), valid 19 Aug 2026 to 15 Feb 2027 | [croyla/mumbai-gtfs](https://github.com/croyla/mumbai-gtfs) | MIT |
| Prabhag boundaries and Census 2011 population | [DataMeet](https://github.com/datameet/Municipal_Spatial_Data) | CC BY-SA 2.5 India |
| Population density 2020 (about 1 km), cropped to Mumbai | [WorldPop](https://hub.worldpop.org/geodata/summary?id=41746), via [india-geodata](https://github.com/yashveeeeeeer/india-geodata) | CC BY 4.0 |

Quality checks on the timetable are saved in `data/processed/data_quality.json`. The population adds up to 12,442,373, the Census 2011 total for Greater Mumbai.

## Project structure

```
app.py                      the two-page Streamlit app
src/config.py               settings (study ward, distances, peak hours)
src/gap.py                  helper functions for the app
scripts/00_crop_worldpop.py   (optional) downloads and crops the WorldPop raster
scripts/01_prepare_data.py  builds all the data the app needs
scripts/02_make_figure.py   draws docs/overview.png
tests/                      automated checks
data/raw/                   source files
data/processed/             results used by the app
docs/METHOD.md              the method in more detail
```

## Limitations

- Residents stand in for demand. Real passenger counts would be better but are not openly available.
- Where residents live inside a prabhag is estimated from WorldPop, a model at about 1 km resolution, not counted. This is least certain in the large, sparsely built-up prabhags 32 and 49.
- Distances are straight lines. No road network or barriers (railway lines, creeks) are used.
- Times in the timetable are scheduled and partly interpolated (only 7.5% are official timepoints).
- Only buses are included, so areas near train or Metro stations may be better connected than shown.
- Population is from 2011 and the timetable is from 2026.
- The suggested stop areas are starting points for planners, not final locations.

## What the project showed

- **Coverage is not the whole story.** A stop nearby does not help much if only a few buses use it. That is why the gap has two parts: no stop nearby, and a stop with too few buses.
- **Counting needs care.** My first version counted a bus once for every stop it passed near a home, which made service look much better than it was. Counting each trip once fixed that.
- **Averages hide the picture.** Across the whole ward, about 27% of residents are underserved, but in prabhags 32, 38, 40, 48 and 49 it is half or more.
- **Assumptions matter.** Spreading residents evenly is reasonable in dense areas but weak in large, sparsely built-up ones, so some results are less certain. The app marks them.
- **Real data has problems.** The timetable has mostly estimated stop times and many routes with no trips. Checking this first stopped me from trusting it blindly.

## How this was built

The topic, Public Transport Demand and Service Gap Analysis, is mine, and my teacher advised me to name a specific area for it. I used an AI assistant (Claude) to build the data script, the app and the tests, and to suggest the study area and the two main questions. I ran the app on my own computer, and I am studying the code so that I can explain it and change it.

## Branches

`main` is this simplified project. The branch `full-version` keeps my earlier, larger version with a journey planner, route pages, network analysis and a Power BI export.

## Credits

Contains data from DataMeet Trust (CC BY-SA 2.5 India) and croyla/mumbai-gtfs (MIT). Map tiles are © OpenStreetMap contributors. Code is released under the MIT License (see `LICENSE`).
