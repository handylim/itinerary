# Itinerary

Okinawa, Sat 12 – Thu 17 Dec 2026, without a car. Published as a website with GitHub Pages:

**https://handylim.github.io/itinerary/**

| Folder | What it holds |
| --- | --- |
| `okinawa-trip/` | The trip: the picture guide, the live map, the map page with built-in maps, what to remember each day, the plan as text, the KML and GeoJSON, and `_src/` (the build and the research behind it). Start with its [README](okinawa-trip/README.md). |
| `okinawa/` | An earlier page: where the centre of Okinawa is (Naha), with its maps. See its [README](okinawa/README.md). |
| `_tests/` | The test scripts and notes of the build. |

`index.html` is the start page of the website and links to all of it.

## Publishing

`.github/workflows/pages.yml` publishes the website on every push to `master`: the two folders above without `_src/` and `_tests/`, plus `index.html`. In the repository settings, Pages has the source "GitHub Actions".

## Rebuilding the trip

`python3 okinawa-trip/_src/itinerary.py` regenerates every file of the trip, and `python3 okinawa-trip/_src/verify.py` checks it against the saved timetables and fare tables; the details are in the README of the trip.
