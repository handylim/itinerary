# Where is the city center of Okinawa? — Naha (那覇市)

Naha is the capital of Okinawa Prefecture. Its downtown core — Kokusai-dori / Kumoji, beside the Prefectural Office — is at
**26.21618 N, 127.68789 E** (the length-wise midpoint of Kokusai-dori, measured on its OpenStreetMap geometry).

Other reference points: Naha City Hall 26.21232, 127.67915 · Okinawa Prefectural Office 26.21236, 127.68098 ·
Naha City area centroid 26.21040, 127.68439 · Naha Airport 3.7 km west.
"Okinawa City" (沖縄市, Koza) is a different city 17.6 km north-east — not the capital.

## Files

| File | What it is |
| --- | --- |
| `naha-city-center-map.html` | The map page shown in the chat (uses the images in `maps/`) |
| `okinawa-city-center.html` | The same three maps as one self-contained interactive vector page (hover names, copy buttons) |
| `naha-city-center.geojson` | The points: city center, city hall, prefectural office, Naha area center, Okinawa City hall |
| `okinawa-municipalities.topo.json` | All 42 municipalities of Okinawa Prefecture as TopoJSON (177 shared arcs) |
| `okinawa-municipalities.geojson` | The same boundaries as GeoJSON |
| `naha-downtown-osm.geojson` | Street extract of central Naha: roads, Yui Rail monorail, stations, land, parks |

Coordinates are `[longitude, latitude]`, WGS84.

## Sources

- Municipal boundaries: 国土数値情報（行政区域データ）, Ministry of Land, Infrastructure, Transport and Tourism of Japan (2021),
  https://nlftp.mlit.go.jp/ksj/ — TopoJSON/GeoJSON via SmartNews Media Institute, https://github.com/smartnews-smri/japan-topography
  (file `N03-21_47_210101`, prefecture code 47 = Okinawa).
- Streets, coastline, monorail, stations, landmarks: © OpenStreetMap contributors, ODbL 1.0, https://www.openstreetmap.org/copyright
