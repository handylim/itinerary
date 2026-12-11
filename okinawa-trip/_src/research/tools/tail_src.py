# ------------------------------------------------------------------ one walk for every output below
def walk():
    for di, d in enumerate(DAYS, 1):
        for plan, S in (('a', d['steps']), ('b', d.get('planb', {}).get('steps', []))):
            for j, s in enumerate(S):
                yield di, d, plan, S, j, s


# ------------------------------------------------------------------ GeoJSON
feats = []
for di, d, plan, S, j, s in walk():
    p = {'day': di, 'date': d['date'], 'plan': plan.upper(), 'step': j + 1, 'time': s[3], 'name': s[4], 'arrive_by': s[5], 'duration': s[7], 'cost': s[8], 'description': s[9]}
    if s[10]:
        p['tip'] = s[10]
    feats.append({'type': 'Feature', 'geometry': {'type': 'Point', 'coordinates': [s[2], s[1]]}, 'properties': p})
    if s[6] and s[6] in R:
        lp = {'day': di, 'plan': plan.upper(), 'leg': s[6], 'from': S[j - 1][4] if j else 'Hotel', 'to': s[4], 'mode': s[5], 'km': R[s[6]]['dist_km'], 'minutes': R[s[6]].get('min')}
        if R[s[6]].get('segs'):
            lp['segments'] = [{'mode': g[0], 'source': g[3], 'from_index': g[1], 'to_index': g[2]} for g in R[s[6]]['segs']]
        feats.append({'type': 'Feature', 'geometry': {'type': 'LineString', 'coordinates': [list(x) for x in R[s[6]]['coords']]}, 'properties': lp})
gj = {'type': 'FeatureCollection', 'name': 'okinawa_itinerary_2026-12-12_17', 'features': feats,
      'attribution': 'Route lines (c) OpenStreetMap contributors (ODbL), via OSRM and the FOSSGIS foot router; bus and coach routes are approximate.'}
open(os.path.join(OUT, 'okinawa-itinerary.geojson'), 'w', encoding='utf-8').write(js(gj) + '\n')

# ------------------------------------------------------------------ KML for Google My Maps (and any other map app)
import html as _html
KCOL = {'walk': 'ff707880', 'rail': 'ffd17f1d', 'bus': 'ff1b96e0', 'tour': 'ff0a76b9', 'ferry': 'ffd65c7c', 'taxi': 'ff707880', 'start': 'ff1f241b'}   # aabbggrr
KICON = {'start': 'wht-circle', 'walk': 'grn-circle', 'rail': 'blu-circle', 'bus': 'ylw-circle', 'tour': 'org-circle', 'ferry': 'purple-circle', 'taxi': 'wht-diamond'}


def kml_line(name, mode, pts, desc):
    return '<Placemark><name>%s</name><styleUrl>#leg-%s</styleUrl><description>%s</description><LineString><tessellate>1</tessellate><coordinates>%s</coordinates></LineString></Placemark>' % (
        _html.escape(name), mode, _html.escape(desc), ' '.join('%.5f,%.5f,0' % (p[0], p[1]) for p in pts))


k = ['<?xml version="1.0" encoding="UTF-8"?>', '<kml xmlns="http://www.opengis.net/kml/2.2">', '<Document>',
     '<name>Okinawa without a car, 12-17 Dec 2026</name>',
     '<description><![CDATA[First-time visit, base in Naha, no car. One folder per day; placemarks are numbered in visiting order. Lines are coloured by how you travel: grey on foot, blue monorail, amber bus, orange tour coach, purple ferry. Bus and coach lines follow roads and are approximate. Hours and prices checked in early December 2026.]]></description>']
for m in MODE:
    k.append('<Style id="stop-%s"><IconStyle><color>%s</color><scale>0.8</scale><Icon><href>http://maps.google.com/mapfiles/kml/paddle/%s.png</href></Icon></IconStyle><LabelStyle><scale>0.7</scale></LabelStyle></Style>' % (m, KCOL[m], KICON[m]))
    k.append('<Style id="leg-%s"><LineStyle><color>%s</color><width>%s</width></LineStyle></Style>' % (m, KCOL[m], 2 if m == 'walk' else 3))
nlines = 0
for di, d in enumerate(DAYS, 1):
    k.append('<Folder><name>Day %d - %s - %s</name>' % (di, d['date'], _html.escape(d['title'])))
    for plan, S in (('a', d['steps']), ('b', d.get('planb', {}).get('steps', []))):
        if plan == 'b':
            k.append('<Folder><name>Day %d, Plan B if the boats stop - %s</name>' % (di, _html.escape(d['planb']['title'])))
        for j, s in enumerate(S):
            meta = [MODE[s[5]][0]] + ([s[7]] if s[7] else []) + ([s[8]] if s[8] else [])
            body = '<![CDATA[<p><b>%s</b></p><p>%s</p>%s]]>' % (_html.escape(' · '.join([s[3] or ''] + meta)), _html.escape(s[9]), ('<p><i>Tip: %s</i></p>' % _html.escape(s[10])) if s[10] else '')
            k.append('<Placemark><name>%d - %s - %s</name><styleUrl>#stop-%s</styleUrl><description>%s</description><Point><coordinates>%.5f,%.5f,0</coordinates></Point></Placemark>' % (
                j + 1, s[3], _html.escape(s[4]), s[5], body, s[2], s[1]))
            if s[6] and s[6] in R:
                r = R[s[6]]
                frm = S[j - 1][4] if j else 'Hotel'
                desc = '%s, %s, %.1f km, about %s min' % (MODE[s[5]][0], 'to '.join(['']) + s[4], r['dist_km'], r.get('min'))
                if r.get('segs'):
                    for g in r['segs']:
                        k.append(kml_line('%d. %s -> %s (%s)' % (j + 1, frm, s[4], MODE[g[0]][0]), g[0], r['coords'][g[1]:g[2]], 'Followed on foot / by rail / by road as drawn; approximate.' if g[0] != 'ferry' else 'Ferry crossing'))
                        nlines += 1
                else:
                    k.append(kml_line('%d. %s -> %s (%s)' % (j + 1, frm, s[4], MODE[s[5]][0]), s[5], r['coords'], desc))
                    nlines += 1
        if plan == 'b':
            k.append('</Folder>')
    k.append('</Folder>')
k += ['</Document>', '</kml>', '']
open(os.path.join(OUT, 'okinawa-itinerary.kml'), 'w', encoding='utf-8').write('\n'.join(k))

# ------------------------------------------------------------------ stand-alone live map page (MapLibre + OpenFreeMap tiles)
LJ = {}
for kk in USED:
    r = R[kk]
    if r.get('segs'):
        pts, sg = r['coords'], [[g[0], g[1], g[2]] for g in r['segs']]
    else:
        pts = dp([tuple(p) for p in r['coords']], 0.00008)
        sg = [[next(s[5] for di, d, plan, S, j, s in walk() if s[6] == kk), 0, len(pts)]]
    LJ[kk] = {'c': [[round(p[0], 5), round(p[1], 5)] for p in pts], 's': sg}
live_days = []
for d in DAYS:
    o = dict(date=d['date'], title=d['title'], v=d['v'], sum=d['sum'], alt=d.get('alt', ''), s=steps_js(d['steps']))
    if d.get('planb'):
        o['b'] = dict(title=d['planb']['title'], sum=d['planb']['sum'], s=steps_js(d['planb']['steps']))
    live_days.append(o)
live = open(os.path.join(TRIP, 'page_live.html'), encoding='utf-8').read()
for key, val in {'__MAPDATA__': 'var V=' + js(VIEWS) + ';\nvar L=' + js(LJ) + ';', '__DATA__': 'var HOME=' + js(ORIGIN) + ';\nvar MODE=' + js(MODE) + ';\nvar D=' + js(live_days) + ';',
                 '__BOOK__': book_html, '__STAY__': STAY, '__KNOW__': know_html}.items():
    assert key in live, key
    live = live.replace(key, val)
assert '__' + 'DATA' not in live
open(os.path.join(OUT, 'okinawa-itinerary-live.html'), 'w', encoding='utf-8').write(live)

# ------------------------------------------------------------------ Markdown
md = ['# Okinawa without a car, Sat 12 - Thu 17 Dec 2026', '', 'Base in Naha (near Miebashi or Kencho-mae station). Relaxed pace, 3 to 6 stops a day.', '',
      'Interactive versions: `okinawa-itinerary-live.html` (open in a browser: live map with every step and leg), `okinawa-itinerary.html` (same, on a built-in map, works without internet), `okinawa-itinerary.kml` (import into Google My Maps to carry the trip in the Google Maps app).', '',
      '## Book these now', ''] + ['- **%s** (%s). %s' % b for b in BOOK] + ['', '## Where to stay', '', STAY, '', '## Good to know', ''] + ['- **%s.** %s' % x for x in KNOW] + ['']
for di, d, plan, S, j, s in walk():
    if j == 0:
        md += ['## Day %d%s - %s - %s' % (di, 'B' if plan == 'b' else '', d['date'], d['title'] if plan == 'a' else d['planb']['title']), '', (d['sum'] if plan == 'a' else d['planb']['sum']), '']
    md += ['%d. **%s - %s** (%s%s%s) · [map](%s)' % (j + 1, s[3], s[4], MODE[s[5]][0], ', ' + s[7] if s[7] else '', ', ' + s[8] if s[8] else '', gm(s[1], s[2])), '   ' + s[9]] + (['   *Tip: ' + s[10] + '*'] if s[10] else [])
    if plan == 'a' and j == len(S) - 1 and d.get('alt'):
        md += ['', 'Alternative: ' + d['alt']]
    if plan == 'a' and j == len(S) - 1 and d.get('planb'):
        md += ['', '**Plan B if the boats stop.** ' + d['planb']['sum'], '']
md += ['', '## Sources', '', 'Map data (c) OpenStreetMap contributors (ODbL); municipal boundaries: kokudo suuchi jouhou (administrative areas), MLIT Japan (2021). '
       'Walking routes: FOSSGIS foot router; road lines: OSRM; monorail alignment: OpenStreetMap. '
       'Opening hours and prices checked on official sites in early December 2026: oki-park.jp/shurijo, churaumi.okinawa, gyokusendo.co.jp, peace-museum.okinawa.jp, himeyuri.or.jp, '
       'vill.zamami.okinawa.jp/ship, yui-rail.co.jp, yanbaru-expressbus.com, okinawastory.jp, city.naha.okinawa.jp, okimu.jp, umikajiterrace.com, ashibinaa.com, data.jma.go.jp.', '']
open(os.path.join(OUT, 'okinawa-itinerary.md'), 'w', encoding='utf-8').write('\n'.join(md))

print('chat page chars', len(page), '| data lines', len(lines), 'max line', max(len(l) for l in lines), '| legs', {x: len(v) for x, v in LEGS.items()}, '| features', len(feats))
print('live page chars', len(live), '| live legs', {x: len(v['c']) for x, v in LJ.items()}, '| kml lines', nlines, '| md chars', len('\n'.join(md)))
