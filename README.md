# Itinerary

Okinawa, Sat 12 – Thu 17 Dec 2026, without a car. Published as a website with GitHub Pages:

**https://handylim.github.io/itinerary/**

| Folder | What it holds |
| --- | --- |
| `okinawa-trip/` | The trip: the picture guide, the live map, the map page with built-in maps, what to remember each day, the plan as text, the KML and GeoJSON, and `_src/` (the build and the research behind it). Start with its [README](okinawa-trip/README.md). |
| `okinawa/` | An earlier page: where the centre of Okinawa is (Naha), with its maps. See its [README](okinawa/README.md). |
| `_tests/` | The test scripts and notes of the build. |
| `tools/` | `md2html.py`, which renders the Markdown notes as web pages when the website is built. |

`index.html` is the start page of the website and links to all of it.

## Publishing

`.github/workflows/pages.yml` publishes the website on every push to `master`: the two folders above without `_src/`, `_tests/` and `tools/`, plus `index.html`. In the repository settings, Pages has the source "GitHub Actions".

During the build, `tools/md2html.py` renders the Markdown notes as web pages, beside their sources: `okinawa-trip/THINGS-TO-REMEMBER.html`, `okinawa-itinerary-text.html` (the plan as text; `okinawa-itinerary.html` is the map page), `README.html` and `VERIFICATION.html`, and `okinawa/README.html`. They exist on the website only, always made from the notes of the commit being published. To try it on a staged copy of the site: `pip install 'markdown>=3.6,<4'` and `python3 tools/md2html.py <site folder>`.

## Rebuilding the trip

`python3 okinawa-trip/_src/itinerary.py` regenerates every file of the trip, and `python3 okinawa-trip/_src/verify.py` checks it against the saved timetables and fare tables; the details are in the README of the trip.
