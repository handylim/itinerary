
KXL = math.cos(math.radians(26.42))
LEVELS = {
    'l0': dict(b=(127.10, 25.95, 128.51, 26.90), r=950), 'l1s': dict(b=(127.58, 26.05, 128.27, 26.50), r=2914), 'l1n': dict(b=(127.70, 26.35, 128.28, 26.74), r=2914),
    'lk': dict(b=(127.24, 26.135, 127.47, 26.290), r=2914), 'l2': dict(b=(127.59, 26.14, 127.77, 26.261), r=8928), 'l3': dict(b=(127.62, 26.165, 127.77, 26.2775), r=14000)}
LV = {k: dict(b=list(v['b']), w=int(round((v['b'][2] - v['b'][0]) * KXL * v['r'])), h=int(round((v['b'][3] - v['b'][1]) * v['r']))) for k, v in LEVELS.items()}
imgs = ''.join('<img class="lv %s %s" data-l="%s" src="%s/zoom/%s-%s.png" alt="">\n' % ('lt' if t == 'light' else 'dk', v, v, MAPS, v, t) for v in LEVELS for t in ('light', 'dark'))

# place labels drawn at run time: [min zoom, max zoom, lon, lat, text, class]; zoom is screen px per projected degree
LB = []


def lab(lo, hi, lon, lat, text, cls):
    LB.append([lo, hi, round(lon, 5), round(lat, 5), text, cls])


lab(0, 2600, 127.40, 26.60, 'East China Sea', 'bigsub'); lab(0, 2600, 128.33, 26.44, 'Pacific Ocean', 'bigsub'); lab(0, 2600, 127.335, 26.112, 'Kerama Islands', 'bigsub')
lab(0, 4200, 128.018, 26.707, 'Kouri I.', 'sub'); lab(0, 4200, 127.807, 26.7135, 'Ie I.', 'sub'); lab(500, 2900, 127.3073, 26.2345, 'Zamami I.', 'sub')
lab(500, 2900, 127.3565, 26.190, 'Tokashiki I.', 'sub'); lab(900, 2900, 127.2792, 26.1994, 'Aka I.', 'sub'); lab(900, 4200, 128.013, 26.6638, 'Yagaji I.', 'sub')
lab(900, 4200, 127.2293, 26.5818, 'Aguni I.', 'sub'); lab(900, 4200, 127.1520, 26.3647, 'Tonaki I.', 'sub'); lab(900, 2600, 127.905, 26.665, 'Motobu Pen.', 'sub')
BIG = ['那覇市', '名護市', '沖縄市', 'うるま市', '宜野湾市', '浦添市', '糸満市', '南城市', '豊見城市']
ROMAJI = {'那覇市': 'Naha', '宜野湾市': 'Ginowan', '石垣市': 'Ishigaki', '浦添市': 'Urasoe', '名護市': 'Nago', '糸満市': 'Itoman', '沖縄市': 'Okinawa City', '豊見城市': 'Tomigusuku',
          'うるま市': 'Uruma', '南城市': 'Nanjo', '国頭村': 'Kunigami', '大宜味村': 'Ogimi', '東村': 'Higashi', '今帰仁村': 'Nakijin', '本部町': 'Motobu', '恩納村': 'Onna', '宜野座村': 'Ginoza',
          '金武町': 'Kin', '伊江村': 'Ie', '読谷村': 'Yomitan', '嘉手納町': 'Kadena', '北谷町': 'Chatan', '北中城村': 'Kitanakagusuku', '中城村': 'Nakagusuku', '西原町': 'Nishihara',
          '与那原町': 'Yonabaru', '南風原町': 'Haebaru', '八重瀬町': 'Yaese', '粟国村': 'Aguni', '渡名喜村': 'Tonaki', '座間味村': 'Zamami', '渡嘉敷村': 'Tokashiki'}
nodes = [e for e in J('wide.json')['elements'] if e['type'] == 'node' and e.get('tags', {}).get('place') in ('city', 'town', 'village')]
nodes.sort(key=lambda e: BIG.index(e['tags']['name']) if e['tags']['name'] in BIG else 100)
for e in nodes:
    t = e['tags']
    name = ROMAJI.get(t['name'], t['name'])
    if t['name'] in BIG:
        lab(0, 4200, e['lon'], e['lat'], name, 'big')
    elif t['place'] == 'town':
        lab(650, 5200, e['lon'], e['lat'], name, 'big')
    else:
        lab(900, 5200, e['lon'], e['lat'], name, 'sub')
STN = {'那覇空港': 'Airport', '赤嶺': 'Akamine', '小禄': 'Oroku', '壺川': 'Tsubogawa', '旭橋': 'Asahibashi', '県庁前': 'Kenchō-mae', '美栄橋': 'Miebashi', '牧志': 'Makishi',
       '安里': 'Asato', 'おもろまち': 'Omoromachi', '古島': 'Furujima', '儀保': 'Gibo', '首里': 'Shuri'}
for e in J('naha2.json')['elements']:
    if e['type'] == 'node' and e.get('tags', {}).get('railway') in ('station', 'halt') and STN.get(e['tags'].get('name')):
        lab(2300, 16000, e['lon'], e['lat'], STN[e['tags']['name']], 'st')
lab(2300, 16000, 127.6575, 26.1965, 'Naha Airport', 'st'); lab(2300, 16000, 127.6845, 26.2305, 'Naha Port', 'st'); lab(2300, 16000, 127.7195, 26.2135, 'Shuri', 'st')

page = open(os.path.join(TRIP, 'page_tpl.html'), encoding='utf-8').read()
for k, v in {'__IMGS__': imgs, '__BOOK__': book_html, '__STAY__': STAY, '__KNOW__': know_html, '__DATA__': data,
             '__MAPDATA__': 'var LEVELS=' + js(LV) + ';\nvar LB=[\n' + ',\n'.join(js(x) for x in LB) + '\n];', '__MODE__': js(MODE), '__VLABEL__': js(VLABEL)}.items():
    assert k in page, k
    page = page.replace(k, v)
assert '__' + 'DATA' not in page
open(os.path.join(OUT, 'okinawa-itinerary.html'), 'w', encoding='utf-8').write(page)

# ------------------------------------------------------------------ GeoJSON
feats = []
for di, d, plan, S, j, s in walk():
    p = {'day': di, 'date': d['date'], 'plan': plan.upper(), 'step': j + 1, 'time': s[3], 'name': full(s), 'arrive_by': s[5], 'duration': s[7], 'cost': s[8], 'description': s[9]}
    if P(s):
        p['name_en'] = s[4]
        p['google_maps'] = gmap(s)
        if photos(s):
            p['photo'] = photos(s)[0]['src']
            p['photo_page'] = photos(s)[0]['page']
    if s[10]:
        p['tip'] = s[10]
    feats.append({'type': 'Feature', 'geometry': {'type': 'Point', 'coordinates': [s[2], s[1]]}, 'properties': p})
    if s[6] and s[6] in R:
        lp = {'day': di, 'plan': plan.upper(), 'step': j + 1, 'leg': s[6], 'from': S[j - 1][4] if j else 'Apartment', 'to': s[4], 'mode': s[5], 'km': R[s[6]]['dist_km'], 'minutes': R[s[6]].get('min')}
        if R[s[6]].get('segs'):
            lp['segments'] = [{'mode': g[0], 'source': g[3], 'from_index': g[1], 'to_index': g[2]} for g in R[s[6]]['segs']]
        feats.append({'type': 'Feature', 'geometry': {'type': 'LineString', 'coordinates': [list(x) for x in R[s[6]]['coords']]}, 'properties': lp})
gj = {'type': 'FeatureCollection', 'name': 'okinawa_itinerary_2026-12-12_17', 'features': feats,
      'attribution': 'Route lines (c) OpenStreetMap contributors (ODbL), via OSRM and the FOSSGIS foot router; bus and coach routes are approximate.'}
open(os.path.join(OUT, 'okinawa-itinerary.geojson'), 'w', encoding='utf-8').write(js(gj) + '\n')

# ------------------------------------------------------------------ KML for Google My Maps (and any other map app)
KCOL = {'walk': 'ff707880', 'rail': 'ffd17f1d', 'bus': 'ff1b96e0', 'tour': 'ff0a76b9', 'ferry': 'ffd65c7c', 'taxi': 'ff707880', 'start': 'ff1f241b'}   # aabbggrr
KICON = {'start': 'wht-circle', 'walk': 'grn-circle', 'rail': 'blu-circle', 'bus': 'ylw-circle', 'tour': 'org-circle', 'ferry': 'purple-circle', 'taxi': 'wht-diamond'}


def length(pts):
    return sum(math.hypot((pts[i + 1][0] - pts[i][0]) * math.cos(math.radians(26.2)), pts[i + 1][1] - pts[i][1]) * 111.0 for i in range(len(pts) - 1))


def kml_line(name, mode, pts, desc):
    return '<Placemark><name>%s</name><styleUrl>#leg-%s</styleUrl><description>%s</description><LineString><tessellate>1</tessellate><coordinates>%s</coordinates></LineString></Placemark>' % (
        esc(name), mode, esc(desc), ' '.join('%.5f,%.5f,0' % (p[0], p[1]) for p in pts))


k = ['<?xml version="1.0" encoding="UTF-8"?>', '<kml xmlns="http://www.opengis.net/kml/2.2">', '<Document>',
     '<name>Okinawa without a car, 12-17 Dec 2026</name>',
     '<description><![CDATA[First-time visit, base at Condominio Makishi Annesso in Naha, no car. One folder per day; placemarks are numbered in visiting order. Lines are coloured by how you travel: grey on foot, blue monorail, amber bus, orange tour coach, purple ferry. Bus and coach lines follow roads and are approximate. Hours and prices checked in early December 2026.]]></description>']
for m in MODE:
    k.append('<Style id="stop-%s"><IconStyle><color>%s</color><scale>0.8</scale><Icon><href>http://maps.google.com/mapfiles/kml/paddle/%s.png</href></Icon></IconStyle><LabelStyle><scale>0.7</scale></LabelStyle></Style>' % (m, KCOL[m], KICON[m]))
    k.append('<Style id="leg-%s"><LineStyle><color>%s</color><width>%s</width></LineStyle></Style>' % (m, KCOL[m], 2 if m == 'walk' else 3))
nlines = 0
for di, d in enumerate(DAYS, 1):
    k.append('<Folder><name>Day %d - %s - %s</name>' % (di, d['date'], esc(d['title'])))
    for plan, S in (('a', d['steps']), ('b', d.get('planb', {}).get('steps', []))):
        if plan == 'b':
            if not S:
                continue
            k.append('<Folder><name>Day %d, %s</name>' % (di, esc(d['planb']['title'])))
        for j, s in enumerate(S):
            meta = [MODE[s[5]][0]] + ([s[7]] if s[7] else []) + ([s[8]] if s[8] else [])
            link = ('<p><a href="%s">%s on Google Maps</a></p>' % (gmap(s), esc(s[4]))) if P(s) else ''
            body = '<![CDATA[<p><b>%s</b></p><p>%s</p>%s%s]]>' % (esc(' · '.join([s[3] or ''] + meta)), esc(s[9]), ('<p><i>Tip: %s</i></p>' % esc(s[10])) if s[10] else '', link)
            k.append('<Placemark><name>%d - %s - %s</name><styleUrl>#stop-%s</styleUrl><description>%s</description><Point><coordinates>%.5f,%.5f,0</coordinates></Point></Placemark>' % (
                j + 1, s[3], esc(full(s)), s[5], body, s[2], s[1]))
            if s[6] and s[6] in R:
                r = R[s[6]]
                frm = S[j - 1][4] if j else 'Apartment'
                desc = '%s, %s, %.1f km, about %s min' % (MODE[s[5]][0], s[4], r['dist_km'], r.get('min'))
                if r.get('segs'):
                    for g in r['segs']:
                        k.append(kml_line('%d. %s -> %s (%s)' % (j + 1, frm, s[4], MODE[g[0]][0]), g[0], r['coords'][g[1]:g[2]], '%s, %.1f km' % (MODE[g[0]][0] + (', ferry crossing' if g[0] == 'ferry' else ''), length(r['coords'][g[1]:g[2]]))))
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
live_vars = ['var HOME=' + js(ORIGIN) + ';', 'var MODE=' + js(MODE) + ';', 'var D=' + js(live_days) + ';', 'var META=' + js(META) + ';', 'var PH=' + js(PH) + ';']
for key, val in {'__MAPDATA__': 'var V=' + js(VIEWS) + ';\nvar L=' + js(LJ) + ';', '__DATA__': '\n'.join(live_vars),
                 '__BOOK__': book_html, '__STAY__': STAY, '__KNOW__': know_html}.items():
    assert key in live, key
    live = live.replace(key, val)
assert '__' + 'DATA' not in live
open(os.path.join(OUT, 'okinawa-itinerary-live.html'), 'w', encoding='utf-8').write(live)

# ------------------------------------------------------------------ place gallery (shown in the chat, also saved as a file)
tpl = open(os.path.join(TRIP, 'page_gallery.html'), encoding='utf-8').read()
cards, n_photos = [], 0


def card(di, plan, d, S, j, s):
    global n_photos
    ph = photos(s)
    cls = 'planb' if plan == 'b' else ''
    pics = ''
    for i, p in enumerate(ph[:2]):
        n_photos += 1
        pics += '<a class="%s" href="%s" target="_blank" rel="noopener"><img src="%s" alt="%s" loading="lazy"></a>' % (
            'p1' if i == 0 else 'p2', p['page'], p['src'], esc(full(s) + ' photo'))
    if s[11] == 'condo':
        pics = '<a class="p1" href="%s" target="_blank" rel="noopener"><img src="%s/maps/condo-map.png" alt="Map around the apartment" loading="lazy"></a>' % (gmap(s), OUT)
    if not pics:
        pics = '<div class="nop1"><span>%s</span></div>' % MODE[s[5]][0]
    how = ' · '.join([x for x in [MODE[s[5]][0], s[7], s[8]] if x])
    title = '<a href="%s" target="_blank" rel="noopener">%s</a>' % (gmap(s), esc(full(s))) if P(s) else esc(s[4])
    credit = ''
    if ph:
        credit = '<p class="credit">Photo%s: %s</p>' % ('s' if len(ph) > 1 else '', ' · '.join('<a href="%s" target="_blank" rel="noopener">%s / %s</a>' % (p['page'], esc(p['a']), esc(p['l'])) for p in ph[:2]))
    return ('<article class="place %s" data-day="%d">\n  <div class="pics">%s</div>\n  <div class="body">\n    <p class="meta"><span class="n">%d</span><span class="tm">%s</span><span class="how">%s</span></p>\n'
            '    <h3>%s</h3>\n    <p class="txt">%s</p>%s%s\n  </div>\n</article>\n') % (
        cls, di, pics, j + 1, esc(s[3]), esc(how), title, esc(s[9]), ('<p class="tip">Tip: %s</p>' % esc(s[10])) if s[10] else '', credit)


sections = []
for di, d in enumerate(DAYS, 1):
    for plan, S in (('a', d['steps']), ('b', d.get('planb', {}).get('steps', []))):
        if not S:
            continue
        head = '<p class="dhead"><b>Day %d · %s</b> · %s</p>\n<p class="dsum">%s</p>\n' % (di, d['date'], esc(d['title'] if plan == 'a' else d['planb']['title']), esc(d['sum'] if plan == 'a' else d['planb']['sum']))
        if plan == 'b':
            head = '<p class="dhead planb"><b>Day %d · %s</b> · %s</p>\n<p class="dsum">%s</p>\n' % (di, d['date'], esc(d['planb']['title']), esc(d['planb']['sum']))
        body = ''.join(card(di, plan, d, S, j, s) for j, s in enumerate(S))
        sections.append('<section class="day %s" data-day="%d" data-plan="%s">\n%s<div class="grid">\n%s</div>\n</section>\n' % ('planb' if plan == 'b' else '', di, plan, head, body))
book_g = ''.join('<li><b>%s</b> <span class="when">(%s)</span> %s</li>' % (esc(b[0]), esc(b[1]), esc(b[2])) for b in BOOK)
know_g = ''.join('<li><b>%s.</b> %s</li>' % (esc(x[0]), esc(x[1])) for x in KNOW)
gal = tpl
for key, val in {'__CARDS__': ''.join(sections), '__BOOK__': book_g, '__KNOW__': know_g, '__STAY__': esc(STAY)}.items():
    assert key in gal, key
    gal = gal.replace(key, val)
assert len(gal) < 200000 and max(len(l) for l in gal.split('\n')) < 2000, (len(gal), max(len(l) for l in gal.split('\n')))
open(os.path.join(OUT, 'okinawa-places.html'), 'w', encoding='utf-8').write(gal)

# ------------------------------------------------------------------ Markdown
md = ['# Okinawa without a car, Sat 12 - Thu 17 Dec 2026', '',
      'Arrive Sat 12 Dec 19:20, depart Thu 17 Dec 20:15 (be at the airport by 17:45). Base: Condominio Makishi Annesso (コンドミニオ マキシ アネッソ), 3 min from Makishi station on Kokusai-dori. Monorail, local buses, one coach day, one ferry day; relaxed pace.', '',
      'Interactive versions: `okinawa-itinerary-live.html` (live map with every step, photo and Google Maps link), `okinawa-places.html` (the photo gallery of every place), `okinawa-itinerary.html` (same itinerary on a built-in map, works without internet), `okinawa-itinerary.kml` (import into Google My Maps to carry the trip in the Google Maps app).', '',
      '## Book these now', ''] + ['- **%s** (%s). %s' % b for b in BOOK] + ['', '## Where you stay', '', STAY, '', '## Good to know', ''] + ['- **%s.** %s' % x for x in KNOW] + ['']
for di, d, plan, S, j, s in walk():
    if j == 0:
        md += ['## Day %d%s - %s - %s' % (di, ' Plan B' if plan == 'b' else '', d['date'], d['title'] if plan == 'a' else d['planb']['title']), '', (d['sum'] if plan == 'a' else d['planb']['sum']), '']
    name = '[%s](%s)' % (full(s), gmap(s)) if P(s) else s[4]
    md += ['%d. **%s - %s** (%s%s%s)' % (j + 1, s[3], name, MODE[s[5]][0], ', ' + s[7] if s[7] else '', ', ' + s[8] if s[8] else ''), '   ' + s[9]] + (['   *Tip: ' + s[10] + '*'] if s[10] else [])
    if plan == 'a' and j == len(S) - 1 and d.get('alt'):
        md += ['', 'Alternative: ' + d['alt']]
md += ['', '## Sources', '',
       'Map data (c) OpenStreetMap contributors (ODbL); walking routes: FOSSGIS foot router; road lines: OSRM; monorail alignment and ferry line: OpenStreetMap. Photos: Wikimedia Commons, authors and licences credited per picture. '
       'Bus and train times from yui-rail.co.jp, yanbaru-expressbus.com and kotsu-okinawa.jp (Ryukyu Bus 82/83/54, Naha Bus 2/5, Yanbaru Express Bus); ferry: the December 2026 schedule of vill.zamami.okinawa.jp; '
       'coach: cerulean-blue.co.jp (C course); aquarium: churaumi.okinawa; other opening hours and prices checked on official sites in early December 2026. '
       'Apartment facts from the property listings (check-in 15:00, check-out 10:00).', '']
open(os.path.join(OUT, 'okinawa-itinerary.md'), 'w', encoding='utf-8').write('\n'.join(md))

print('chat page chars', len(page), '| data lines', len(lines), 'max line', max(len(l) for l in lines), '| features', len(feats))
print('live page chars', len(live), '| gallery chars', len(gal), 'photos', n_photos, '| kml lines', nlines, '| md chars', len('\n'.join(md)))
