#!/usr/bin/env python3
"""Geometry for the itinerary legs: walking routes, the monorail alignment and bus / coach / taxi road lines.
Run once for everything:  python3 legs_extra.py   -> walklegs.json
or rebuild selected legs and merge:  python3 legs_extra.py d5 d6a1
The generator merges that file (load()) so every output shares one geometry.
Leg keys encode day, plan and step: d6a4_kintiti_naminoue = day 6, plan A, step 4."""
import json, math, os, runpy, subprocess, time

TRIP = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(TRIP, 'walklegs.json')
FOOT = 'https://routing.openstreetmap.de/routed-foot/route/v1/driving/%s?overview=full&geometries=geojson&steps=false'
CAR = 'https://router.project-osrm.org/route/v1/driving/%s?overview=full&geometries=geojson&steps=false'
KX = math.cos(math.radians(26.2))
D = runpy.run_path(os.path.join(TRIP, 'days_data.py'))      # coordinates + DAYS (constants are (lat, lon))
CX = {k: [v[1], v[0]] for k, v in D.items() if isinstance(v, tuple) and len(v) == 2 and all(isinstance(x, float) for x in v)}   # -> [lon, lat]


def curl(url, post=None):
    cmd = ['curl', '-s', '-m', '60', '-A', 'okinawa-itinerary-builder/1.0', url]
    if post is not None:
        cmd += ['-X', 'POST', '-H', 'Content-Type: application/json', '-d', post]
    return subprocess.run(cmd, capture_output=True, text=True).stdout


def hav(a, b):
    return math.hypot((b[0] - a[0]) * KX, b[1] - a[1]) * 111.0


def length(pts):
    return sum(hav(pts[i], pts[i + 1]) for i in range(len(pts) - 1))


def dp(pts, tol):
    def d(p, a, b):
        ax, ay, bx, by = a[0] * KX, a[1], b[0] * KX, b[1]
        dx, dy = bx - ax, by - ay
        L = dx * dx + dy * dy
        t = 0 if L == 0 else max(0, min(1, ((p[0] * KX - ax) * dx + (p[1] - ay) * dy) / L))
        return math.hypot(p[0] * KX - (ax + t * dx), p[1] - (ay + t * dy))

    def rec(p):
        if len(p) < 3:
            return p
        i = max(range(1, len(p) - 1), key=lambda k: d(p[k], p[0], p[-1]))
        return rec(p[:i + 1])[:-1] + rec(p[i:]) if d(p[i], p[0], p[-1]) > tol else [p[0], p[-1]]
    return rec(pts)


def foot(a, b):
    """Walking route: FOSSGIS foot router first, Valhalla as the fallback."""
    r = curl(FOOT % ('%s,%s;%s,%s' % (a[0], a[1], b[0], b[1])))
    try:
        c = json.loads(r)['routes'][0]['geometry']['coordinates']
        if len(c) >= 2:
            return [list(p) for p in c], length(c) / 4.6 * 60, 'fossgis-foot'
    except Exception as e:
        print('   foot via FOSSGIS failed:', str(e)[:80], r[:100])
    body = json.dumps({'locations': [{'lat': a[1], 'lon': a[0]}, {'lat': b[1], 'lon': b[0]}], 'costing': 'pedestrian', 'units': 'kilometers'})
    r = curl('https://valhalla1.openstreetmap.de/route', body)
    try:
        c = decode_polyline(json.loads(r)['trip']['legs'][0]['shape'])
        return c, length(c) / 4.6 * 60, 'valhalla-pedestrian'
    except Exception as e:
        print('   foot via Valhalla failed:', str(e)[:80], r[:120])
    return [[a[0], a[1]], [b[0], b[1]]], hav(a, b) / 4.6 * 60, 'straight'


def car(a, b, via=()):
    """Road line between two stops (OSRM); via = optional waypoints that keep a local bus on its road."""
    pts = [a] + list(via) + [b]
    r = curl(CAR % ';'.join('%s,%s' % (p[0], p[1]) for p in pts))
    try:
        rt = json.loads(r)['routes'][0]
        return [list(p) for p in rt['geometry']['coordinates']], rt['duration'] / 60, 'osrm-car'
    except Exception as e:
        print('   car failed:', str(e)[:80], r[:100])
        return [[a[0], a[1]], [b[0], b[1]]], hav(a, b) / 40 * 60, 'straight'


def decode_polyline(s):
    pts, lat, lon, i = [], 0, 0, 0
    while i < len(s):
        for which in (0, 1):
            shift, res = 0, 0
            while True:
                c = ord(s[i]) - 63
                i += 1
                res |= (c & 31) << shift
                shift += 5
                if c < 32:
                    break
            d = ~(res >> 1) if res & 1 else res >> 1
            if which == 0:
                lat += d
            else:
                lon += d
        pts.append([lon / 1e6, lat / 1e6])
    return pts


# ---------------------------------------------------------------- monorail alignment (OSM relation 9637967) and stations
mono = json.load(open(os.path.join(TRIP, 'mono.json'), encoding='utf-8'))
LINE = json.load(open(os.path.join(TRIP, 'monorail_line.json')))['coords']
STA = {e['tags']['name:en']: [e['lon'], e['lat']] for e in mono['elements'] if e['type'] == 'node' and e.get('tags', {}).get('name:en')}
STA['Kenchō-mae'] = STA['Prefectural Office']
# published Yui Rail minutes (differences of the official station-to-airport times, yui-rail.co.jp, Dec 2026)
RAILMIN = {frozenset(('Naha Airport', 'Miebashi')): 14, frozenset(('Miebashi', 'Shuri')): 13, frozenset(('Shuri', 'Makishi')): 11,
           frozenset(('Makishi', 'Naha Airport')): 16, frozenset(('Makishi', 'Shuri')): 11, frozenset(('Makishi', 'Asahibashi')): 5,
           frozenset(('Omoromachi', 'Makishi')): 3, frozenset(('Kenchō-mae', 'Makishi')): 3, frozenset(('Kenchō-mae', 'Shuri')): 14,      # official Shuri station table: 県庁前駅 320円 / 14分
           frozenset(('Makishi', 'Akamine')): 12, frozenset(('Asahibashi', 'Akamine')): 7, frozenset(('Furujima', 'Makishi')): 5,
            frozenset(('Kenchō-mae', 'Makishi')): 3}      # differences of the official station-to-Makishi minutes


def nearest_on_line(p):
    return min(range(len(LINE)), key=lambda i: hav(LINE[i], p))


def rail(a, b):
    ia, ib = nearest_on_line(STA[a]), nearest_on_line(STA[b])
    seg = LINE[ia:ib + 1] if ia <= ib else LINE[ib:ia + 1][::-1]
    return seg, RAILMIN[frozenset((a, b))]


legs = {}


def build(key, day, plan, step, segs):
    """segs: list of (mode, kind, a, b) or (mode, kind, a, b, via); kinds: foot, car, rail (station names)."""
    pts, ranges, total = [], [], 0.0
    for seg in segs:
        mode, kind, a, b = seg[:4]
        via = seg[4] if len(seg) > 4 else ()
        if kind == 'foot':
            c, mins, src = foot(a, b)
            c = dp(c, 0.00004)
        elif kind == 'car':
            c, mins, src = car(a, b, via)
            c = dp(c, 0.00006)
        elif kind == 'rail':
            c, mins = rail(a, b)
            c, src = dp(c, 0.00003), 'osm-monorail'
        else:
            raise ValueError('unknown leg kind %r' % kind)
        if pts and hav(pts[-1], c[0]) < 0.03:
            c = c[1:]
        if len(c) < 2 and not pts:
            continue
        i0 = len(pts)
        pts += [[round(p[0], 6), round(p[1], 6)] for p in c]
        if len(pts) - i0 < 2:
            continue
        ranges.append([mode, i0, len(pts), src])
        total += mins
        time.sleep(1.1)
    legs[key] = dict(coords=pts, dist_km=round(length(pts), 2), min=round(total), segs=ranges)
    print('  %-28s D%d%s step %d  %4d pts  %6.2f km  %3d min  %s' % (key, day, plan, step, len(pts), legs[key]['dist_km'], legs[key]['min'], [(r[0], r[3]) for r in ranges]))


def stop(day, plan, i):
    S = D['DAYS'][day - 1]['steps'] if plan == 'a' else D['DAYS'][day - 1]['planb']['steps']
    return list(S[i][1:3][::-1])


def plan():
    """The legs to build: (leg key, day, plan, step index, segments)."""
    C = CX
    return [
        # ---- Day 1
        ('d1a1_airport_makishi', 1, 'a', 1, [('rail', 'rail', 'Naha Airport', 'Makishi')]),
        ('d1a2_makishi_condo', 1, 'a', 2, [('walk', 'foot', C['MAKISHI_STA'], C['CONDO'])]),
        ('d1a3_condo_steak88', 1, 'a', 3, [('walk', 'foot', C['CONDO'], C['STEAK88'])]),
        ('d1a4_steak88_blueseal', 1, 'a', 4, [('walk', 'foot', C['STEAK88'], C['BLUESEAL'])]),
        # ---- Day 2
        ('d2a0_condo_shuri', 2, 'a', 0, [('rail', 'rail', 'Makishi', 'Shuri')]),
        ('d2a1_shuri_kinjo', 2, 'a', 1, [('walk', 'foot', C['SHURI_STA'], C['KINJO'])]),
        ('d2a2_kinjo_seiden', 2, 'a', 2, [('walk', 'foot', C['KINJO'], C['SEIDEN'])]),
('d2a3_seiden_eibun', 2, 'a', 3, [('walk', 'foot', C['SEIDEN'], C['SHURI_STA']), ('rail', 'rail', 'Shuri', 'Makishi'), ('walk', 'foot', C['MAKISHI_STA'], C['EIBUN'])]),
('d2a4_eibun_kokusai', 2, 'a', 4, [('walk', 'foot', C['EIBUN'], C['KOKUSAI'])]),
        ('d2a5_kokusai_museum', 2, 'a', 5, [('walk', 'foot', C['KOKUSAI'], C['MUSEUM'])]),
        ('d2a6_museum_market', 2, 'a', 6, [('walk', 'foot', C['MUSEUM'], C['OMOROMACHI_STA']), ('rail', 'rail', 'Omoromachi', 'Makishi'), ('walk', 'foot', C['MAKISHI_STA'], C['MARKET'])]),
        # ---- Day 3 (breakfast, then the Yanbaru Express Bus: one plan)
        ('d3a0_condo_hanahana', 3, 'a', 0, [('walk', 'foot', C['CONDO'], C['HANAHANA'])]),
        ('d3a1_hanahana_kencho', 3, 'a', 1, [('walk', 'foot', C['HANAHANA'], C['CONDO']), ('walk', 'foot', C['CONDO'], C['KENCHO_KITAGUCHI'])]),   # home after breakfast, then west along Kokusai-dori
        ('d3a2_kencho_churaumi', 3, 'a', 2, [('bus', 'car', C['KENCHO_KITAGUCHI'], C['KINENKOEN_IN']), ('walk', 'foot', C['KINENKOEN_IN'], C['CHURAUMI'])]),
        ('d3a3_churaumi_okichan', 3, 'a', 3, [('walk', 'foot', C['CHURAUMI'], C['OKICHAN'])]),
        ('d3a4_okichan_churaumi', 3, 'a', 4, [('walk', 'foot', C['OKICHAN'], C['CHURAUMI'])]),
        ('d3a5_churaumi_bise', 3, 'a', 5, [('walk', 'foot', C['CHURAUMI'], C['BISE'])]),
        ('d3a6_bise_kinenkoen', 3, 'a', 6, [('walk', 'foot', C['BISE'], C['KINENKOEN_OUT'])]),
        ('d3a7_furujima_warayui', 3, 'a', 7, [('bus', 'car', C['KINENKOEN_OUT'], STA['Furujima']), ('rail', 'rail', 'Furujima', 'Makishi'), ('walk', 'foot', C['MAKISHI_STA'], C['WARAYUI'])]),
        # ---- Day 5 plan A (breakfast, then the cave and the memorials by local bus)
        ('d5a0_condo_potama', 5, 'a', 0, [('walk', 'foot', C['CONDO'], C['POTAMA'])]),
        ('d5a1_potama_terminal', 5, 'a', 1, [('walk', 'foot', C['POTAMA'], C['MAKISHI_STA']), ('rail', 'rail', 'Makishi', 'Asahibashi'), ('walk', 'foot', C['ASAHIBASHI_STA'], C['BUS_TERMINAL'])]),
        ('d5a2_terminal_world', 5, 'a', 2, [('bus', 'car', C['BUS_TERMINAL'], C['GYOKUSENDO_MAE']), ('walk', 'foot', C['GYOKUSENDO_MAE'], C['OKINAWA_WORLD'])]),
        ('d5a3_world_peace', 5, 'a', 3, [('walk', 'foot', C['OKINAWA_WORLD'], C['GYOKUSENDO_MAE']), ('bus', 'car', C['GYOKUSENDO_MAE'], C['HEIWA_IRIGUCHI']), ('walk', 'foot', C['HEIWA_IRIGUCHI'], C['PEACE_MUSEUM'])]),
        ('d5a4_peace_himeyuri', 5, 'a', 4, [('walk', 'foot', C['PEACE_MUSEUM'], C['HEIWA_IRIGUCHI']), ('bus', 'car', C['HEIWA_IRIGUCHI'], C['HIMEYURI'])]),
        ('d5a5_himeyuri_terminal', 5, 'a', 5, [('bus', 'car', C['HIMEYURI'], C['ITOMAN_BT']), ('bus', 'car', C['ITOMAN_BT'], C['BUS_TERMINAL'])]),
        # ---- 12 Dec 2026: day 5 goes on to Umikaji Terrace for the sunset (monorail to Akamine, taxi up the hill, TK02 and monorail home)
        ('d5a6_terminal_akamine', 5, 'a', 6, [('walk', 'foot', C['BUS_TERMINAL'], C['ASAHIBASHI_STA']), ('rail', 'rail', 'Asahibashi', 'Akamine')]),
        ('d5a7_akamine_umikaji', 5, 'a', 7, [('taxi', 'car', STA['Akamine'], C['UMIKAJI'])]),
        ('d5a8_umikaji_condo', 5, 'a', 8, [('walk', 'foot', C['UMIKAJI'], C['UMIKAJI_BS']), ('bus', 'car', C['UMIKAJI_BS'], C['AKAMINE_BS']), ('walk', 'foot', C['AKAMINE_BS'], STA['Akamine']), ('rail', 'rail', 'Akamine', 'Makishi'), ('walk', 'foot', C['MAKISHI_STA'], C['CONDO'])]),
        # ---- Day 4 plan A (breakfast, bus 29 to Zakimi Castle, walk, bus 29 to American Village, bus 28 home)
        ('d4a0_condo_hanahana', 4, 'a', 0, [('walk', 'foot', C['CONDO'], C['HANAHANA'])]),
        ('d4a1_hanahana_makishi', 4, 'a', 1, [('walk', 'foot', C['HANAHANA'], C['MAKISHI_BS'])]),
        ('d4a2_makishi_zakimi', 4, 'a', 2, [('bus', 'car', C['MAKISHI_BS'], C['ZAKIMI_BS'], (C['MIHAMA_BS'], C['ZAKIMI_IRIGUCHI_BS']))]),
        ('d4a3_zakimi_castle', 4, 'a', 3, [('walk', 'foot', C['ZAKIMI_BS'], C['ZAKIMI_CASTLE'])]),
        ('d4a4_castle_soba', 4, 'a', 4, [('walk', 'foot', C['ZAKIMI_CASTLE'], C['ZAKIMI_SOBA'])]),
        ('d4a5_soba_yachimun', 4, 'a', 5, [('walk', 'foot', C['ZAKIMI_SOBA'], C['YACHIMUN'])]),
        ('d4a6_yachimun_mihama', 4, 'a', 6, [('walk', 'foot', C['YACHIMUN'], C['ZAKIMI_IRIGUCHI_BS']), ('bus', 'car', C['ZAKIMI_IRIGUCHI_BS'], C['MIHAMA_BS'])]),
        # ---- American Village: a loop on foot, bus stop -> American Depot -> Depot Island -> Seaside Building -> Sunset Beach -> boardwalk -> dinner -> bus stop
        ('d4a7_mihama_depot', 4, 'a', 7, [('walk', 'foot', C['MIHAMA_BS'], C['AMDEPOT'])]),
        ('d4a8_depot_island', 4, 'a', 8, [('walk', 'foot', C['AMDEPOT'], C['DEPOT'])]),
        ('d4a9_island_seaside', 4, 'a', 9, [('walk', 'foot', C['DEPOT'], C['DEPOT_SEASIDE'])]),
        ('d4a10_seaside_beach', 4, 'a', 10, [('walk', 'foot', C['DEPOT_SEASIDE'], C['SUNSET_BEACH'])]),
        ('d4a11_beach_dinner', 4, 'a', 11, [('walk', 'foot', C['SUNSET_BEACH'], C['BOARDWALK']), ('walk', 'foot', C['BOARDWALK'], C['HANS'])]),
        ('d4a12_dinner_terminal', 4, 'a', 12, [('walk', 'foot', C['HANS'], C['MIHAMA_BS']), ('bus', 'car', C['MIHAMA_BS'], C['BUS_TERMINAL'])]),
        # ---- Day 4 plan B (monorail, TK02 to the outlet, Umikaji Terrace) was dropped on 12 Dec 2026: American Village is the one plan of that day
        # ---- Day 6
        ('d6a0_condo_locker', 6, 'a', 0, [('walk', 'foot', C['CONDO'], C['MAKISHI_STA'])]),
        ('d6a1_locker_shikinaen', 6, 'a', 1, [('walk', 'foot', C['MAKISHI_STA'], C['ASATO_BS']), ('bus', 'car', C['ASATO_BS'], C['SHIKINAEN_MAE']), ('walk', 'foot', C['SHIKINAEN_MAE'], C['SHIKINAEN'])]),
        ('d6a2_shikinaen_tsuboya', 6, 'a', 2, [('walk', 'foot', C['SHIKINAEN'], C['SHIKINAEN_MAE']), ('bus', 'car', C['SHIKINAEN_MAE'], C['ASATO_BS']), ('walk', 'foot', C['ASATO_BS'], C['TSUBOYA'])]),
('d6a3_tsuboya_kintiti', 6, 'a', 3, [('walk', 'foot', C['TSUBOYA'], C['KINKICHI'])]),
('d6a4_kintiti_naminoue', 6, 'a', 4, [('walk', 'foot', C['KINKICHI'], C['FUKUSHUEN']), ('walk', 'foot', C['FUKUSHUEN'], C['NAMINOUE'])]),
        ('d6a5_naminoue_kokusai', 6, 'a', 5, [('walk', 'foot', C['NAMINOUE'], C['KENCHO_STA']), ('rail', 'rail', 'Kenchō-mae', 'Makishi'), ('walk', 'foot', C['MAKISHI_STA'], C['KOKUSAI'])]),
        ('d6a6_kokusai_airport', 6, 'a', 6, [('walk', 'foot', C['KOKUSAI'], C['MAKISHI_STA']), ('rail', 'rail', 'Makishi', 'Naha Airport'), ('walk', 'foot', C['AIRPORT_STA'], C['AIRPORT_INT'])]),
    ]


if __name__ == '__main__':
    import sys
    want = sys.argv[1:]                                   # e.g.  python3 legs_extra.py d5 d6a1   rebuilds only those legs
    todo = plan()
    if want:
        old = json.load(open(OUT, encoding='utf-8'))
        keep = {k for p in todo for k in (p[0],)}
        merged = {k: v for k, v in old.items() if k in keep}          # drops legs that no longer belong to the itinerary
        for p in todo:
            if p[0] in merged and not any(p[0].startswith(w) for w in want):
                legs[p[0]] = merged[p[0]]
        todo = [p for p in todo if any(p[0].startswith(w) for w in want)]
        print('rebuilding', len(todo), 'legs:', ' '.join(p[0] for p in todo))
    else:
        print('building legs:')
    for p in todo:
        build(*p)
    json.dump(legs, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False)
    print('wrote', OUT, os.path.getsize(OUT), 'bytes', len(legs), 'legs')


def load():
    return json.load(open(OUT, encoding='utf-8'))
