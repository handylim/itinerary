#!/usr/bin/env python3
"""Checks the itinerary's transit facts against the saved official timetables, machine to machine.

    python3 verify.py          one line per check; exit status 1 if any check fails

What is checked, and from which saved source (all under research/):
  * local buses 83, 54, 82, 89, 28, 29, 228, 5   kotsu-okinawa.org weekday timetables (kotsu/*.html)
  * TK01/TK02 (Umikaji Liner)                     the Tokyo Bus timetable PDF, rendered and read with the macOS OCR engine by
                                                   columns (research/tk02/tk02_grid.py -> tk02_wd.json); its text layer drops empty cells
  * Yanbaru Express Bus                          the official timetable and fare images, read with the macOS OCR engine (yanbaru/*.jpg)
  * fares of buses 28/29 and 82                   zone tables of the operators: Okinawa Bus (okinawabus/fares.json) and Ryukyu Bus
                                                   (ryukyu/fares82.json, OCR of the PDF); the kotsu tables only give fares from each route's start
  * Yui Rail (monorail)                          yui-rail.co.jp station tables (yui/*)
  * walking times                                the route planner's minutes (walklegs.json)
  * opening hours                                every arrival against the hours and closing days of the place (HOURS, CLOSED)
  * Google Maps links                           every ride knows its stops, so it can be opened as its own leg (STOP_XY)
  * monorail stops                             every "N stops" of the plan is counted again on the station order
  * phrasebook                                   every phrase has an alphabet spelling in plain ASCII (phrases.py)
  * how fares are paid                           the class of each ride against the operators' cashless table (days_data.PAY; report E)
  * ride signs and Japanese names (12 Dec)   every destination sign has its spelling in Latin letters (sayit.py); every Japanese
                                                 name in brackets in the guide's notes is spelled as a research report spells it;
                                                 a day with two plans shows one at a time; the chat page stays under its limit
  * the guide's notes                            every stop has notes or is listed as without; every point names a row of a research
                                                 report that is confirmed, and whose quote was found on its page (quotecheck.py);
                                                 the notes are on every page and in both Markdown files (tourguide.py)
A timetable number that the itinerary gets wrong fails here, before it reaches the traveller."""
import html as _h
import glob
import importlib.util
import json
import math
import os
import re
import runpy
import subprocess
import sys

SRC = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(SRC, 'research')
sys.path.insert(0, os.path.join(RES, 'kotsu'))
from kt import tables as ktables  # noqa: E402  parser for the saved kotsu-okinawa.org timetables

D = runpy.run_path(os.path.join(SRC, 'days_data.py'))
ROWS = []


def chk(name, status, detail=''):
    ROWS.append((name, status, detail))


def hm(s):
    m = re.search(r'(\d{1,2}):(\d{2})', s or '')
    return '%d:%02d' % (int(m.group(1)), int(m.group(2))) if m else None


def mins(t):
    h, m = t.split(':')
    return int(h) * 60 + int(m)


def yen(s):
    m = re.search(r'¥([\d,]+)', s or '')
    return int(m.group(1).replace(',', '')) if m else None


def tabtime(t):
    """'748' -> '7:48' (times as printed in the saved tables); anything else -> None"""
    return '%d:%02d' % (int(t) // 100, int(t) % 100) if re.fullmatch(r'\d{3,4}', t) else None


def rides():
    for di, d in enumerate(D['DAYS'], 1):
        for plan, S in (('a', d['steps']), ('b', d.get('planb', {}).get('steps', []))):
            for j, s in enumerate(S):
                rs = s[12] if len(s) > 12 and s[12] else []
                yield di, plan, j, s, rs


# ------------------------------------------------------------------ local buses (kotsu-okinawa.org)
KFILE = {'83': '50_54_83', '54': '50_54_83', '82': '82', '89': '89', '28': '28_29_228', '29': '28_29_228', '228': '28_29_228', '5': '5'}
_kt = {}


def ktable(route, tab):
    """one saved weekday table: route number per column, stop order, and every printed row per stop name
    (a stop can have two rows, e.g. a loop that passes the terminal twice)"""
    key = (route, tab)
    if key not in _kt:
        fn = os.path.join(RES, 'kotsu', '%s_%s.html' % (KFILE[route], tab))
        T = ktables(fn) if tab in ('down1', 'up1') and os.path.exists(fn) else []
        if len(T) < 2:
            _kt[key] = None
        else:
            rows = T[1]
            first = next(i for i, c in enumerate(rows[1]) if c == '停留所') + 1
            stops, order = {}, []
            for r in rows[2:]:
                name = r[first - 1]
                if not name or name == '停留所':
                    continue
                stops.setdefault(name, []).append((r[:first], r[first:]))
                if name not in order:
                    order.append(name)
            _kt[key] = dict(nums=rows[0][first:], order=order, stops=stops)
    return _kt[key]


def direction(route, board, alight):
    """(the table in which this bus runs board -> alight, the table for the opposite direction)"""
    for tab, rev in (('down1', 'up1'), ('up1', 'down1')):
        T = ktable(route, tab)
        if T and board in T['stops'] and alight in T['stops'] and T['order'].index(board) < T['order'].index(alight):
            return tab, rev
    return None, None


def fare_in(T, board, alight):
    """fare paid for board -> alight in one table: the fare column whose origin is the boarding stop (¥),
    or any column when boarding inside the Naha ¥280 area"""
    best = None
    for fb, _ in T['stops'].get(board, []):
        for fa, _ in T['stops'].get(alight, []):
            for i in range(min(len(fb), len(fa)) - 1):
                if fb[i] == '¥' or fb[i] == '280':
                    v = int(fa[i]) if re.fullmatch(r'\d+', fa[i]) else None      # table cells are bare numbers
                    if v is not None and (best is None or v < best[0]):
                        best = (v, 'from %s' % board if fb[i] == '¥' else 'inside the ¥280 area')
    return best


def kotsu_fare(route, board, alight):
    tab, rev = direction(route, board, alight)
    for T, b, a in ((ktable(route, tab), board, alight), (ktable(route, rev), alight, board)):
        if T:
            f = fare_in(T, b, a)
            if f:
                return f[0], 'fare %s (%s table)' % (f[1], 'same' if b == board else 'reverse')
    return None, None


def kotsu_check(ctx, r):
    route = r['no']
    tab, _ = direction(route, r['board'], r['alight'])
    if not tab:
        chk(ctx + ' stops', 'FAIL', '%s -> %s is not served by bus %s in either direction of the saved timetable' % (r['board'], r['alight'], route))
        return
    T = ktable(route, tab)
    cols = [c for c, n in enumerate(T['nums']) if n == route]
    dep, arr = hm(r['dep']), hm(r['arr'])
    approx = r['arr'].lower().startswith('about')
    hit, note = None, ''
    for c in cols:                                   # the first matching pair of printed rows is the ride
        for _, tb in T['stops'][r['board']]:
            if not dep or tabtime(tb[c]) != dep:
                continue
            for k, (_, ta) in enumerate(T['stops'][r['alight']]):
                if arr and tabtime(ta[c]) == arr:
                    hit, note = (c, k), '' if k == 0 else '(the %d. printed row of this stop)' % (k + 1)
    if hit is None and not dep:                      # a frequent bus: only the arrival is claimed
        for c in cols:
            for k, (_, ta) in enumerate(T['stops'][r['alight']]):
                if arr and tabtime(ta[c]) == arr:
                    hit, note = (c, k), '(frequent bus: only the arrival is in the table)'
    if hit is None and approx:                       # an approximate arrival: within 10 minutes of the printed one
        best = None
        for c in cols:
            if dep:
                for _, tb in T['stops'][r['board']]:
                    if tabtime(tb[c]) == dep:
                        for _, ta in T['stops'][r['alight']]:
                            if tabtime(ta[c]):
                                d = abs(mins(tabtime(ta[c])) - mins(arr))
                                if best is None or d < best[0]:
                                    best = (d, (c, 0))
        if best and best[0] <= 10:
            hit, note = best[1], '(approximate: the table says %s)' % tabtime(T['stops'][r['alight']][0][1][hit[0]])
    label = ctx + ' bus %s %s %s -> %s %s' % (route, r['board'], r['dep'], r['alight'], r['arr'])
    if hit is None:
        chk(label, 'FAIL', 'no departure of bus %s in the %s table matches' % (route, tab))
    else:
        c, k = hit
        chk(label, 'OK', note or 'table %s: %s -> %s' % (tab, tabtime(T['stops'][r['board']][0][1][c]), tabtime(T['stops'][r['alight']][k][1][c])))
        m = re.search(r'\((\d{1,2}:\d\d) bus\)', r['arr'])
        if m and not dep:
            chk(ctx + ' connecting bus', 'OK' if tabtime(T['stops'][r['board']][0][1][c]) == hm(m.group(1)) else 'FAIL', 'table %s' % tabtime(T['stops'][r['board']][0][1][c]))
    fare, how = bus_fare(route, r['board'], r['alight'])
    stated = yen(r['fare'])
    if fare is None:
        chk(ctx + ' fare', 'est.', 'no zone table for this ride; itinerary says %s' % r['fare'])
    else:
        chk(ctx + ' fare', 'OK' if fare == stated else 'FAIL', '%s = ¥%d%s' % (how, fare, '' if fare == stated else ', itinerary says ¥%d' % stated))


# ------------------------------------------------------------------ fares: the operators' zone tables
def _mod(path):
    import runpy
    return runpy.run_path(path)


def bus_fare(route, board, alight):
    """(fare, how) for one ride: the operator's zone table where the kotsu table cannot give it (rides that do not start
    at the route's first stop), else the kotsu fare column of the boarding stop's origin."""
    tab, _ = direction(route, board, alight)
    d = {'down1': 'down', 'up1': 'up'}.get(tab)
    try:
        if route in ('28', '29', '228') and d:
            m = _mod(os.path.join(RES, 'okinawabus', 'parse.py'))
            f, how = m['fare'](d, board, alight)
            if f:
                return f, 'Okinawa Bus zone table, ' + str(how)
        if route == '82' and d:
            m = _mod(os.path.join(RES, 'ryukyu', 'parse82.py'))
            f, how = m['fare'](d, board, alight)
            if f:
                return f, 'Ryukyu Bus zone table, ' + str(how)
    except Exception as e:  # noqa: BLE001
        chk('fare tables for bus %s' % route, 'skip', str(e)[:70])
    return kotsu_fare(route, board, alight)


# ------------------------------------------------------------------ TK01/TK02 Umikaji Liner (OCR grid of the official PDF)
def tk02_grid():
    fn = os.path.join(RES, 'tk02', 'tk02_wd.json')
    if not os.path.exists(fn):
        subprocess.run([sys.executable, os.path.join(RES, 'tk02', 'tk02_grid.py')], capture_output=True)
    return json.load(open(fn, encoding='utf-8')) if os.path.exists(fn) else {}


def tk02_check(ctx, r, g):
    if not g:
        chk(ctx + ' TK02', 'skip', 'tk02_wd.json missing')
        return
    norm = lambda x: re.sub(r'\s+', '', x)
    find = lambda name: next((k for k in g['down'] if norm(name) in norm(k) or norm(k) in norm(name)), None)
    kb, ka = find(r['board']), find(r['alight'])
    if not kb or not ka:
        chk(ctx + ' TK02 stops', 'FAIL', 'stop not in the TK02 table: %s / %s' % (r['board'], r['alight']))
        return
    order = list(g['down'])
    d = 'down' if order.index(kb) < order.index(ka) else 'up'
    dep, arr = hm(r['dep']), hm(r['arr'])
    buses = sorted(n for n, t in g[d][kb].items() if t == dep)
    got = [g[d][ka].get(n) for n in buses]
    ok = bool(buses) and all(t == arr for t in got)
    chk(ctx + ' TK02 %s %s -> %s %s' % (r['board'], r['dep'], r['alight'], r['arr']), 'OK' if ok else 'FAIL',
        'official PDF (OCR grid, weekday %s): bus %s leaves %s at %s and reaches %s at %s' % (d, '/'.join(buses) or '-', kb, dep, ka, '/'.join(got) or '-') if ok else
        'official PDF (OCR grid, weekday %s): %s -> %s, bus %s, table says %s' % (d, kb, ka, '/'.join(buses) or '-', '/'.join(got) or '-'))


# ------------------------------------------------------------------ Yanbaru Express Bus (OCR of the official images)
def ocr_rows(image):
    out = image[:-4] + '.ocr.txt'
    if not os.path.exists(out) and os.path.exists(os.path.join(RES, 'ocr', 'ocr')):
        res = subprocess.run([os.path.join(RES, 'ocr', 'ocr'), image], capture_output=True, text=True)
        open(out, 'w', encoding='utf-8').write(res.stdout)
    if not os.path.exists(out):
        return None
    R = {}
    for l in open(out, encoding='utf-8'):
        p = l.split(' ', 4)
        if len(p) == 5:
            R.setdefault(int(p[0]) // 14, []).append((int(p[1]), p[4].strip()))
    return R


def ocr_cell(R, stop, dep_no):
    """time printed in the row of 'stop' under the column of departure 'dep_no' (e.g. '3便')"""
    hdr = next((sorted(v) for v in R.values() if any(t == dep_no for x, t in v)), None)
    row = next((sorted(v) for v in R.values() if any(stop in t for x, t in v)), None)
    if not hdr or not row:
        return None
    x = next(x for x, t in hdr if t == dep_no)
    best = None
    for x0, t in row:
        for k, tm in enumerate(re.findall(r'\d{1,2}:\d\d', t)):
            w = x0 + (300 if len(re.findall(r'\d{1,2}:\d\d', t)) > 1 else 0) * k
            if best is None or abs(w - x) < abs(best[0] - x):
                best = (w, tm)
    return hm(best[1]) if best else None


def yanbaru_check():
    d, u = ocr_rows(os.path.join(RES, 'yanbaru', 'time-d.jpg')), ocr_rows(os.path.join(RES, 'yanbaru', 'time-u.jpg'))
    if not d or not u:
        chk('Yanbaru Express Bus', 'skip', 'OCR tool or image missing')
        return
    want = [('outward 5便 県庁北口', d, '県庁北口', '5便', '10:20'), ('outward 5便 記念公園前', d, '記念公園前', '5便', '12:25'),
            ('outward 3便 県庁北口', d, '県庁北口', '3便', '8:40'), ('outward 3便 記念公園前', d, '記念公園前', '3便', '10:45'),
            ('outward 1便 県庁北口', d, '県庁北口', '1便', '6:40'), ('outward 1便 記念公園前', d, '記念公園前', '1便', '8:45'),
            ('return 22便 記念公園前', u, '記念公園前', '22便', '17:15'), ('return 22便 古島駅前', u, '古島駅前', '22便', '19:12'),
            ('return 22便 県庁北口', u, '県庁北口', '22便', '19:30'), ('return 22便 那覇空港国内線', u, '那覇空港国内線', '22便', '19:45'),
            ('return 20便 記念公園前', u, '記念公園前', '20便', '16:15'), ('return 20便 古島駅前', u, '古島駅前', '20便', '18:12'), ('return 20便 県庁北口', u, '県庁北口', '20便', '18:32')]
    for name, R, stop, dep_no, exp in want:
        got = ocr_cell(R, stop, dep_no)
        chk('Yanbaru %s' % name, 'OK' if got == exp else 'FAIL', 'OCR reads %s, itinerary says %s' % (got, exp))
    fa = os.path.join(RES, 'ocr', 'fare.ocr.txt')
    if os.path.exists(fa):                                   # fare table: row = alighting stop, first box = fares from stops 1, 2, 3 …
        T_ = [l.split(' ', 4) for l in open(fa, encoding='utf-8').read().split('\n') if l.strip()]
        rowp = [p for p in T_ if len(p) == 5 and '前25' in p[4]]
        rowk = [p for p in T_ if len(p) == 5 and p[4].strip() in ('2',) and int(p[0]) < 700]
        box = [p for p in T_ if len(p) == 5 and rowp and abs(int(p[0]) - int(rowp[0][0])) < 40 and int(p[1]) < 300]
        if rowp and rowk and box:
            vals = [int(x.replace(',', '')) for x in re.findall(r'[12],[09]00', box[0][4])]
            no = int(rowk[0][4])
            chk('Yanbaru fare 県庁北口 -> 記念公園前', 'OK' if len(vals) >= no and vals[no - 1] == 1900 else 'FAIL', 'OCR reads %s for stops 1..%d; itinerary says ¥1,900' % (vals, len(vals)))
    row = next((sorted(v) for v in u.values() if any('記念公園前' in t for x, t in v)), [])
    last = max([hm(t) for x, t in row for t in re.findall(r'\d{1,2}:\d\d', t)] or ['0:00'], key=mins)
    chk('Yanbaru last bus of the day from 記念公園前', 'OK' if last == '17:15' else 'FAIL', 'OCR reads %s' % last)


# ------------------------------------------------------------------ Yui Rail (monorail)
def yui_table(name):
    fn = os.path.join(RES, 'yui', name)
    if not os.path.exists(fn):
        return {}
    s = open(fn, encoding='utf-8', errors='replace').read()
    s = re.sub(r'<script.*?</script>|<style.*?</style>', ' ', s, flags=re.S)
    s = re.sub(r'\s+', ' ', _h.unescape(re.sub(r'<[^>]+>', ' ', s)))
    return {m.group(1): (int(m.group(2)), int(m.group(3))) for m in re.finditer(r'([一-龥ぁ-ヶーA-Za-z]+駅) (\d{3}) \(\d{2,3}\) (\d+) ', s)}


RAIL = {'ゆいレール': 'https___www_yui-rail_co_jp_routemap_makishi_', 'ゆいレール (from Shuri)': 'https___www_yui-rail_co_jp_routemap_syuri_'}


def yui_check(ctx, r, YM, YS, YA=None):
    board, alight = r['board'], r['alight']
    table = None
    if board == '旭橋駅' and alight == '赤嶺駅':
        table = (YA or {}).get('赤嶺駅')          # the station page of Asahibashi, saved on 12 Dec 2026
    if board == '牧志駅' or alight == '牧志駅':
        table = YM.get(alight if board == '牧志駅' else board)
    elif board == '首里駅' or alight == '首里駅':
        table = YS.get(alight if board == '首里駅' else board)
    dep, arr = hm(r['dep']), hm(r['arr'])
    ride = mins(arr) - mins(dep) if dep and arr else None
    if not table:
        chk(ctx + ' monorail time', 'est.', 'no station table saved for %s -> %s; itinerary says %d min, %s' % (board, alight, ride or 0, r['fare']))
        return
    fare, minutes = table
    ok = ride == minutes and yen(r['fare']) == fare
    chk(ctx + ' monorail %s -> %s' % (board, alight), 'OK' if ok else 'FAIL', 'official table: %d min, ¥%d; itinerary: %s min, %s' % (minutes, fare, ride, r['fare']))
    if board in STATIONS and alight in STATIONS:
        # the sign of the operator's timetable: toward the airport 那覇空港 (every train); toward Shuri てだこ浦西 (nearly every train: the others end at 首里)
        want_dest = '那覇空港' if STATIONS.index(alight) < STATIONS.index(board) else 'てだこ浦西'
        okd = r['dest'] == want_dest or (want_dest == 'てだこ浦西' and r['dest'] == '首里' and 'any train' in (r['via'] or ''))
        chk(ctx + ' monorail direction %s -> %s' % (board, alight), 'OK' if okd else 'FAIL',
            'sign %s (that of the operator’s timetable for this direction: %s)%s' % (r['dest'], want_dest, '; any train' if 'any train' in (r['via'] or '') else ''))


# ------------------------------------------------------------------ Yui Rail: which destination signs the monorail carries (the operator's timetable in force since 6 Sep 2026)
YUI_TT = {'weekday': 'timetable_12280_weekday.json', 'holiday': 'timetable_12280_holiday.json'}     # saved on 12 Dec 2026: /common/json/timetable/normal/12280_1.json and _2.json


def yui_signs_check():
    """The station pages name the two directions (上り線 = 那覇空港方面, 下り線 = てだこ浦西方面) and the marks of a train that does not run the whole line
    (首 = it ends at 首里, 牧 = at 牧志, ▲ = it starts at this station). Read from the saved timetables: every train toward the airport is bound for 那覇空港;
    toward Shuri nearly every train is bound for てだこ浦西 and the others end at 首里 (or, on Fridays, at 牧志). So a ride of the plan toward Shuri must
    show てだこ浦西 and say that any train will do. Added on 12 Dec 2026, after cards toward Makishi had been found with the signs 首里 and 那覇空港."""
    rows, bad, n = [], [], 0
    for name, fn in YUI_TT.items():
        p = os.path.join(RES, 'yui', fn)
        if not os.path.exists(p):
            bad.append(fn + ' is missing')
            continue
        st = json.load(open(p, encoding='utf-8'))['stations']
        up = [e for s in st.values() for h, es in s['upLine'].items() for e in es]
        down = [e for h, es in st['nahakuko']['downLine'].items() for e in es]
        other = sorted({e['label'] for e in up if e['label'] and e['label'] != '▲'})
        shuri = [h + ':' + e['minutes'] for h, es in st['nahakuko']['downLine'].items() for e in es if e['label'] == '首']
        whole = sum(1 for e in down if not e['label'])
        rows.append('%s: %d trains reach the airport, all for 那覇空港; from the airport %d toward Shuri: %d on to てだこ浦西, %d end at 首里 (%s), %d at 牧志' % (
            name, len(st['nahakuko']['upLine']) and sum(len(v) for v in st['nahakuko']['upLine'].values()), len(down), whole, len(shuri),
            (shuri[0] + '–' + shuri[-1]) if shuri else '-', sum(1 for e in down if e['label'] == '牧')))
        if other:
            bad.append('%s: a train toward the airport carries %s' % (name, '/'.join(other)))
    for di, plan, j, s_, rs in rides():
        for r in rs:
            if r['no'] != 'ゆいレール':
                continue
            n += 1
            if r['dest'] not in ('てだこ浦西', '那覇空港'):
                bad.append('Day %d step %d: sign %s' % (di, j + 1, r['dest']))
            elif r['dest'] == 'てだこ浦西' and 'any train' not in (r['via'] or ''):
                bad.append('Day %d step %d: toward てだこ浦西 without “any train”' % (di, j + 1))
    chk('Monorail signs: %d monorail rides carry one of the two signs of the operator, and each ride toward Shuri says that any train will do' % n,
        'OK' if not bad and len(rows) == 2 else 'FAIL', '; '.join(bad[:3]) or '; '.join(rows))


# ------------------------------------------------------------------ walking times
def attach_legs(walklegs):
    """Give every step the key of the leg that leads to it, exactly as the generator does (the keys encode day, plan, step)."""
    for k in walklegs:
        m = re.match(r'd(\d+)([ab])(\d+)_', k)
        if m:
            S = D['DAYS'][int(m.group(1)) - 1]['steps'] if m.group(2) == 'a' else D['DAYS'][int(m.group(1)) - 1]['planb']['steps']
            if int(m.group(3)) < len(S):
                S[int(m.group(3))][6] = k


def walk_checks(walklegs):
    """Every step that states a walking time: the planner's minutes for the walking parts of the leg that leads to it."""
    attach_legs(walklegs)
    kx = math.cos(math.radians(26.2))

    def length(pts):                                    # the planner stores [lon, lat]; 111 km per degree of latitude
        return sum(math.hypot((pts[i + 1][0] - pts[i][0]) * kx, pts[i + 1][1] - pts[i][1]) * 111.0 for i in range(len(pts) - 1))
    for di, plan, j, s, rs in rides():
        stated = sum(int(x) for x in re.findall(r'(\d+) min walk', s[7] or ''))          # every walk of the step, added up
        leg = walklegs.get(s[6]) if s[6] else None
        if not stated or not leg or not leg.get('segs'):
            continue
        pts = leg['coords']
        walked = sum(length(pts[g[1]:g[2]]) for g in leg['segs'] if g[0] == 'walk')
        if walked < 0.03:
            continue                                    # the walk happens after this leg (e.g. from a station to the sight)
        router = round(walked / 4.6 * 60)
        chk('Day %d%s step %d walk to %s' % (di, ' Plan B' if plan == 'b' else '', j + 1, s[4]), 'OK' if router <= stated <= router + 12 else 'CHECK',
            'itinerary %d min, route planner %d min (%.2f km)' % (stated, router, walked))
    if not any(r[2].startswith('itinerary') and 'route planner' in r[2] for r in ROWS):
        chk('walking times', 'skip', 'walklegs.json missing or empty')


# ------------------------------------------------------------------ opening hours against arrival times: every sight with a hard end is reached in time
import datetime  # noqa: E402
HOURS = {  # place key: (opens, last entry or last order, closes, note); hours from the official pages quoted in the research reports
    'steak88': ('10:00', '22:30', '23:00', 'open 10:00–23:00, last order 22:30'),
    'blueseal_kokusai': ('', '', '22:30', 'closes about 22:30 (23:00 on Fridays and Saturdays, say listings)'),
    'shuri_castle': ('08:30', '17:30', '18:00', 'paid zone 8:30–18:00, ticket sales end 17:30 (Dec–Mar)'),
    'kinjo': ('09:00', '17:30', '18:00', 'Tamaudun 9:00–18:00, last entry 17:30'),
    'eibun': ('11:00', '19:30', '20:00', 'open 11:00–20:00, last order 19:30'),
    'museum': ('09:00', '17:30', '18:00', 'Tue–Thu and Sun 9:00–18:00, last entry 17:30'),
    'market': ('', '19:45', '21:00', 'cooking counter for 1st-floor purchases until 19:45; 2nd-floor kitchens until 21:00, last order 20:00'),
    'warayui': ('17:30', '22:30', '23:00', '17:30–23:00, food last order 22:30'),
    'zakimi_soba': ('11:00', '', '16:00', '11:00–16:00 or until sold out'),
    'yachimun': ('', '', '18:00', 'shops about 10:00–18:00 (the Kita-gama shop 9:30–17:30, closed 13:00–14:00)'),
    'hans': ('', '22:00', '23:00', 'food last order 22:00; closes 23:00 (listings)'),
    'okinawa_world': ('09:00', '16:00', '17:30', '9:00–17:30, last entry 16:00'),
    'peace_park': ('09:00', '16:30', '17:00', 'museum 9:00–17:00, exhibition room until 16:30'),
    'himeyuri': ('09:00', '17:00', '17:25', '9:00–17:25, last entry 17:00'),
    'shikinaen': ('09:00', '', '17:30', '9:00–17:30 in winter'),
    'kinkichi': ('11:00', '', '16:00', '11:00–16:00 or until sold out'),
    'okichan': ('', '', '17:30', 'theatre, turtle and manatee pools until 17:30'),
    'ryutan': ('18:00', '', '22:00', 'lanterns 18:00–22:00'),
    'ashibinaa': ('10:00', '', '20:00', 'shops 10:00–20:00'),
    'umikaji': ('10:00', '', '20:00', 'shops 10:00–20:00 (restaurants 11:00–21:00)'),
    'churaumi': ('08:30', '17:30', '18:30', '8:30–18:30, last admission 17:30'),
    'dotonbori': ('08:00', '20:00', '21:00', '8:00–21:00, last order 20:00 (closed only on the 4th Sunday of a month)'),
    'hanahana': ('06:30', '13:59', '14:00', '6:30–14:00, last order 13:59, closed Wednesdays'),
    'potama': ('07:00', '', '20:00', '7:00–20:00, open every day'),
    'manzamo': ('08:00', '', '19:00', 'Nov–Feb 8:00–19:00'),
}
CLOSED = {  # place key: (weekdays on which it is closed, Monday = 0; note)
    'museum': ([0], 'closed Mondays'), 'kinkichi': ([0], 'closed Mondays'), 'zakimi_soba': ([3, 4], 'closed Thursdays and Fridays'),
    'shikinaen': ([2], 'closed Wednesdays'), 'naminoue': ([2], 'the Fukushuen garden on the way closes Wednesdays'), 'hanahana': ([2], 'closed Wednesdays'),
}


def onsite(s):
    """minutes the step plans at the place: the last number of its duration ('15 min walk · 1 h 15' -> 75, '2 h 30' -> 150); 30 if none"""
    parts = [p.strip() for p in (s[7] or '').split('·') if p.strip()]
    if parts:
        h = re.search(r'(\d+) h(?: (\d+))?', parts[-1])
        m = re.search(r'(\d+) min', parts[-1])
        if h:
            return int(h.group(1)) * 60 + int(h.group(2) or 0)
        if m:
            return int(m.group(1))
    return 30


def hours_checks():
    n = 0
    for di, d in enumerate(D['DAYS'], 1):
        wd = datetime.datetime.strptime(d['date'], '%a %d %b %Y').weekday()
        for plan, S in (('a', d['steps']), ('b', d.get('planb', {}).get('steps', []))):
            for j, s in enumerate(S):
                key = s[11] if len(s) > 11 else None
                ctx = 'Day %d%s %s' % (di, ' Plan B' if plan == 'b' else '', s[4][:34])
                if key in CLOSED and wd in CLOSED[key][0]:
                    chk('Closed day: ' + ctx, 'FAIL', 'visited on a weekday on which it is %s' % CLOSED[key][1])
                if key not in HOURS:
                    continue
                opens, last, closes, note = HOURS[key]
                arr, need = mins(hm(s[3])), onsite(s)          # minutes since midnight
                n += 1
                if opens and arr < mins(opens):
                    status, why = 'FAIL', 'arrives %d min before it opens at %s' % (mins(opens) - arr, opens)
                elif arr >= mins(closes):
                    status, why = 'FAIL', 'arrives after it closes at %s' % closes
                elif last and arr > mins(last):
                    status, why = 'FAIL', 'arrives after the last entry or order at %s' % last
                elif arr + need > mins(closes):
                    status, why = 'CHECK', 'only %d min there before it closes at %s (the step plans %d)' % (mins(closes) - arr, closes, need)
                else:
                    status, why = 'OK', 'arrives %s, %d min there%s; %s' % (s[3], need, (', %d min before the last entry or order' % (mins(last) - arr)) if last else '', note)
                chk('Hours: ' + ctx, status, why)
    if not n:
        chk('Opening hours', 'skip', 'no step with hours')


# ------------------------------------------------------------------ back-up buses named in the text: read from the saved weekday timetables
def later_bus_checks():
    """The later buses the plan names as back-ups, so that a missed bus is a known delay and not a guess."""
    want = [  # (route, boarding stop, alighting stop, the bus of the plan, the next bus printed after it)
        ('5', '安里', '識名園前', '8:47', '9:06'), ('5', '識名園前', '安里', '10:47', '11:23'),
        ('29', '座喜味入口', '美浜アメリカンビレッジ入口', '13:38', '16:43'), ('28', '美浜アメリカンビレッジ入口', '那覇バスターミナル', '19:38', '20:10'),
        ('82', '平和祈念堂入口', 'ひめゆりの塔前', '14:11', '15:26'), ('82', '平和祈念堂入口', 'ひめゆりの塔前', '15:26', '16:31'), ('89', '糸満バスターミナル', '那覇バスターミナル', '16:00', '16:20')]
    for route, board, alight, mine, later in want:
        tab, _rev = direction(route, board, alight)                 # the saved table in which this bus runs board -> alight
        T = ktable(route, tab) if tab else None
        times = sorted(v for _fares, cells in (T['stops'].get(board, []) if T else []) for c, n in enumerate(T['nums']) if n == route for v in [tabtime(cells[c])] if v)   # every departure of this route at this stop, in order
        got = times[times.index(mine) + 1] if mine in times else None
        label = 'Later bus: bus %s at %s after %s' % (route, board, mine)
        if got is None:
            chk(label, 'skip', 'no saved weekday table shows bus %s from %s to %s' % (route, board, alight))
        else:
            chk(label, 'OK' if got == later else 'FAIL', 'saved weekday table: the next departure is %s; the plan says %s' % (got, later))


# ------------------------------------------------------------------ Google Maps links: every ride can be opened as its own leg, every step has a directions link
def link_checks():
    """The pages build two kinds of Google Maps link: directions to a step's place with no origin (the app starts from the phone's
    position) and, for each ride, the leg from the boarding stop to the alighting stop. The second needs the positions of both stops."""
    n, bad, al_fb = 0, [], 0
    XY = D.get('STOP_XY', {})
    for di, plan, j, s, rs in rides():
        for r in rs:
            n += 1
            if not r.get('bo'):
                bad.append('Day %d%s step %d: %s from %s has no stop position' % (di, ' Plan B' if plan == 'b' else '', j + 1, r['no'], r['board']))
            if not r.get('al'):
                al_fb += 1                       # the alighting stop is not in the table: the link ends at the step's own position
    chk('Links: %d rides with a Google Maps leg link' % n, 'OK' if not bad else 'FAIL', '; '.join(bad[:4]) or ('every ride knows its boarding stop; %d end at the step\u2019s position' % al_fb))
    kinds = set()
    for di, d in enumerate(D['DAYS'], 1):
        for s in d['steps']:
            kinds.add((s[1], s[2]))
    chk('Links: every step has a position for its directions link', 'OK' if all(24 < la < 27.5 and 126 < lo < 129 for la, lo in kinds) else 'FAIL', '%d distinct positions, all on Okinawa Island' % len(kinds))


# ------------------------------------------------------------------ monorail stops: every "N stops" of the plan is counted again on the station order
STATIONS = ['那覇空港駅', '赤嶺駅', '小禄駅', '奥武山公園駅', '壺川駅', '旭橋駅', '県庁前駅', '美栄橋駅', '牧志駅', '安里駅', 'おもろまち駅', '古島駅', '市立病院前駅', '儀保駅', '首里駅', '石嶺駅', '経塚駅', '浦添前田駅', 'てだこ浦西駅']   # Yui Rail, all 19 stations (route map of yui-rail.co.jp)
STN_EN = {'Naha Airport': '那覇空港駅', 'Akamine': '赤嶺駅', 'Asahibashi': '旭橋駅', 'Kenchō-mae': '県庁前駅', 'Makishi': '牧志駅', 'Omoromachi': 'おもろまち駅',
          'Furujima': '古島駅', 'Shuri': '首里駅', 'Tedako-Uranishi': 'てだこ浦西駅'}
NUM = {'one': 1, 'two': 2, 'three': 3, 'four': 4, 'five': 5, 'six': 6, 'seven': 7, 'eight': 8, 'nine': 9, 'ten': 10}


def stop_checks():
    """Every sentence of the plan that says how many stops a monorail ride takes is counted again on the station order. Only sentences
    that name both stations are counted, so nothing is guessed. (Added on 9 Dec 2026: two rides were one stop short.)"""
    n, bad, order = 0, [], '|'.join(sorted(STN_EN, key=len, reverse=True))
    for di, plan, j, s_, rs in rides():
        for text in (s_[9], s_[10]):
            for sent in re.split(r'(?<=[.;])\s+', text or ''):
                m = re.search(r'\b(one|two|three|four|five|six|seven|eight|nine|ten) stops?\b', sent)
                names = re.findall('(%s)' % order, sent) if m else []
                if not m or len(names) < 2:
                    continue
                n += 1
                real = abs(STATIONS.index(STN_EN[names[0]]) - STATIONS.index(STN_EN[names[1]]))
                if real != NUM[m.group(1)]:
                    bad.append('Day %d%s step %d: %s from %s to %s are %d' % (di, ' Plan B' if plan == 'b' else '', j + 1, m.group(0), names[0], names[1], real))
    chk('Stops: %d statements about the number of monorail stops' % n, 'OK' if not bad else 'FAIL', '; '.join(bad[:4]) or 'each agrees with the 19-station order, Naha Airport to Tedako-Uranishi')


# ------------------------------------------------------------------ the shape of every step: twelve fields and a place that exists
def shape_checks():
    """A step is a list of twelve fields (the twelfth is the key of its place); a missing comma between two strings merges two fields
    without any other sign. Added on 9 Dec 2026, after exactly that had happened to one step."""
    PL = json.load(open(os.path.join(SRC, 'places.json'), encoding='utf-8'))
    bad, n = [], 0
    for di, plan, j, s_, rs in rides():
        n += 1
        if len(s_) < 12 or not s_[11] or s_[11] not in PL:
            bad.append('Day %d%s step %d (%s): %d fields, place %r' % (di, ' Plan B' if plan == 'b' else '', j + 1, s_[4][:30], len(s_), s_[11] if len(s_) > 11 else None))
    chk('Shape: %d steps, each with twelve fields and a known place' % n, 'OK' if not bad else 'FAIL', '; '.join(bad[:4]) or 'every step names a place of places.json')


# ------------------------------------------------------------------ the guide's notes (tourguide.py): every stop is decided, every fact has a checked source, every page carries the notes
CHAT_PAGE = '/private/var/folders/tw/y0t1g0ks5snfdktp2dt1fjzr0000gn/T/opencode/trip/chat/okinawa-places.chat.html'


def tour_checks():
    tg = runpy.run_path(os.path.join(SRC, 'tourguide.py'))
    TOUR, NO_NOTES, points = tg['TOUR'], set(tg.get('NO_NOTES', ())), tg['points']
    rep = {}
    for path in sorted(glob.glob(os.path.join(RES, 'verify', '*.md'))):          # (report, row) -> the statuses of its lines
        pre = os.path.basename(path).split('_')[0]
        for line in open(path, encoding='utf-8'):
            f = [x.strip() for x in line.rstrip('\n').split(' | ')]
            if line.startswith('#') or len(f) < 5:
                continue
            rep.setdefault((pre, f[0]), []).append(f[1].split(' ')[0].rstrip(',;'))
    quotes = {}
    if os.path.exists(os.path.join(RES, 'verify', 'N_quotes.json')):
        quotes = json.load(open(os.path.join(RES, 'verify', 'N_quotes.json'), encoding='utf-8'))
    n, keys, bad, cited, badq = 0, set(), [], 0, []
    for di, d in enumerate(D['DAYS'], 1):
        for plan, S in (('a', d['steps']), ('b', d.get('planb', {}).get('steps', []))):
            for j, s in enumerate(S):
                key = 'd%d%s%d' % (di, plan, j)
                keys.add(key)
                t = TOUR.get(key)
                if not t:
                    if key not in NO_NOTES:
                        bad.append('%s (%s) has no notes and is not listed as without' % (key, s[4][:28]))
                    continue
                n += 1
                if not (2 <= len(points(t, True)) <= 4 and len(points(t, True)) <= len(t['l']) <= 6) or not t.get('n') or not t.get('ss'):
                    bad.append('%s: %d points on the chat page, %d in all, or a name or a source missing' % (key, len(points(t, True)), len(t['l'])))
                refs = t.get('ss', '').split()
                for b in t['l']:
                    refs += b[2].split() if len(b) > 2 and b[2] else ['?']
                for r in refs:
                    cited += 1
                    f, rid = r.split(':', 1) if ':' in r else (r[0].upper(), r)
                    st = rep.get((f, rid))
                    if not st:
                        bad.append('%s names a row that is not in the reports: %s' % (key, r))
                    elif not any(x in st for x in ('CONFIRMED', 'CORRECTION', 'WIKI')):
                        bad.append('%s names a row that is not confirmed: %s' % (key, r))
                    if f.startswith('N') and (quotes.get(f, {}).get(rid) or [None, None])[1] is not True:
                        badq.append('%s:%s' % (f, rid))
    bad += (['steps listed as without notes that do not exist: ' + ' '.join(sorted(NO_NOTES - keys))] if NO_NOTES - keys else [])
    bad += (['rows whose quote was not found on its page (run quotecheck.py): ' + ' '.join(sorted(set(badq))[:10])] if badq else [])
    chk('Guide’s notes: %d stops with notes, %d without by decision, %d source rows named' % (n, len(NO_NOTES), cited), 'OK' if not bad else 'FAIL',
        '; '.join(bad[:5]) or 'every stop is decided; every point names a source row that is confirmed, and whose quote stands on its page')
    out = os.path.dirname(SRC)                                                   # the pages and the files carry the notes: the first words of each
    files = {'saved guide': 'okinawa-places.html', 'chat page': CHAT_PAGE, 'live map': 'okinawa-itinerary-live.html',
             'built-in map': 'okinawa-itinerary.html', 'Markdown': 'okinawa-itinerary.md', 'reminders': 'THINGS-TO-REMEMBER.md'}
    miss = []
    for name, fn in files.items():
        path = fn if fn.startswith('/') else os.path.join(out, fn)
        try:
            txt = _h.unescape(open(path, encoding='utf-8').read())
        except OSError as e:
            miss.append('%s: %s' % (name, str(e)[:40]))
            continue
        for key, t in sorted(TOUR.items()):
            probe = t['s'][:40]
            if probe not in txt and json.dumps(probe, ensure_ascii=False)[1:-1] not in txt:
                miss.append('%s lacks %s' % (name, key))
    chk('Guide’s notes: carried by the three pages, the Markdown and the reminders', 'OK' if not miss else 'FAIL',
        '; '.join(miss[:5]) or 'every note is in the saved guide, the chat page, the live map, the built-in map, the Markdown and THINGS-TO-REMEMBER.md')


CHAT_LIMIT = 198000          # the chat takes a page of at most 200,000 characters, passed whole; the rest is room to spare


def notes_checks():
    """The additions of 12 Dec 2026: how to say the Japanese on the ride cards, the Japanese names in the guide's notes,
    a day with two plans shown one at a time, and the size of the chat page."""
    si = runpy.run_path(os.path.join(SRC, 'sayit.py'))
    SAY, NSAY = si['SAY'], si['NSAY']
    rides_ = []
    for d in D['DAYS']:
        for s in d['steps'] + d.get('planb', {}).get('steps', []):
            for r in (s[12] if len(s) > 12 and s[12] else []):
                rides_.append((r['dest'], r['dest_en'], r['no']))
    bad = [x[0] for x in rides_ if x[0] not in SAY] + [x[0] for x in rides_ if SAY.get(x[0]) and not re.fullmatch(r'[A-Za-z,\- ]+', SAY[x[0]])]
    plain = sorted({x[0] for x in rides_ if x[0] in SAY and not SAY[x[0]]})
    chk('Ride signs: %d rides, every destination sign has its spelling in Latin letters' % len(rides_), 'OK' if not bad else 'FAIL',
        '; '.join(bad[:4]) or ('%d signs with a spelling; without one, because the English on the card already is the name: %s' % (len({x[0] for x in rides_}) - len(plain), ', '.join(plain))))
    badges = sorted({x[2] for x in rides_ if re.search(r'[\u3040-\u30ff]', x[2])})
    chk('Ride signs: the names written in Japanese on the badges of the cards have a spelling', 'OK' if all(b in NSAY for b in badges) else 'FAIL', ', '.join(badges))
    tg = runpy.run_path(os.path.join(SRC, 'tourguide.py'))['TOUR']
    names = set()
    for v in tg.values():
        for txt in [v['s']] + [b[0] + b[1] for b in v['l']]:
            names.update(re.findall(r'（([^）]*[\u3040-\u30ff\u4e00-\u9fff][^）]*)）', txt))
    corpus = ''.join(open(os.path.join(RES, 'verify', f), encoding='utf-8').read() for f in os.listdir(os.path.join(RES, 'verify')) if f.endswith('.md'))
    everyday = {'上焼き'}                 # the report quotes the word with its reading attached (「上焼じょうやち」)
    miss = sorted(n for n in names if n not in corpus and n not in everyday)
    chk('Guide’s notes: %d Japanese names in brackets, each spelled as a research report spells it' % len(names), 'OK' if not miss else 'FAIL', '; '.join(miss[:6]) or 'no spelling comes from memory')
    try:
        g = open(os.path.join(os.path.dirname(SRC), 'okinawa-places.html'), encoding='utf-8').read()
    except OSError:
        g = ''
    # every ride card of the saved guide: each name written in Japanese is followed by English, and has its spelling
    JP = re.compile(r'[\u3040-\u30ff\u4e00-\u9fff]+')
    cards = re.findall(r'<div class="ride">(.*?)</div>', g)
    prob = []
    for c in cards:
        badge = re.search(r'<span class="rno">(.*?)</span>', c).group(1)
        if JP.search(badge) and not re.search(r'<small>[A-Za-z ,\-]+</small>', badge):
            prob.append('badge without a spelling: ' + badge[:20])
        m = re.search(r'<span class="rdest"><b>(.*?)</b><span>(.*?)</span>(.*?)</span>', c)
        if not m or not re.search(r'[A-Za-z]', m.group(2)) or '<i class="say">say: ' not in m.group(3):
            prob.append('destination without English or spelling: ' + c[:40])
        for via in re.findall(r'<i>(.*?)</i>', m.group(3) if m else ''):
            for name in JP.findall(via):
                if not re.match(re.escape(name) + r' \([^)]*[A-Za-z][^)]*\)', via[via.index(name):]):
                    prob.append('via without a spelling: ' + name)
        for mm in re.finditer(r'<b>([^<]*[\u3040-\u30ff\u4e00-\u9fff][^<]*)</b>([^<]*)', c.replace(m.group(0), '') if m else c):     # the stops where you board and get off
            if not re.search(r'[A-Za-z]', mm.group(2)):
                prob.append('stop without English: ' + mm.group(1)[:16])
    stops = sum(len(re.findall(r'<b>', c)) for c in cards)
    chk('Ride cards: %d cards, %d names in Japanese: each has English, each destination and badge its spelling, each note its reading' % (len(cards), stops), 'OK' if cards and not prob else 'FAIL', '; '.join(prob[:5]) or 'nothing in Japanese is left without its English')
    strip = ('.pics.two,.pics.three{display:flex;gap:6px}' in g) and ('flex:0 0 calc(14% - 4px)' in g)
    chk('Picture guide: the photo strip has one gap (6 px) and room after the last photo, so that the last photo can lie flush with the left edge', 'OK' if strip else 'FAIL', 'the rule of the strip as the saved guide carries it')
    try:
        lv = open(os.path.join(os.path.dirname(SRC), 'okinawa-itinerary-live.html'), encoding='utf-8').read()
    except OSError:
        lv = ''
    mt = re.search(r'<button[^>]*id="mtoggle"[^>]*>(.*?)</button>', lv)
    chk('Live map: the map-size control is an icon with a name for the screen reader (44 px round, no words)', 'OK' if mt and 'aria-label="Bigger map"' in lv and '<svg' in mt.group(1) and 'width:44px;height:44px' in lv else 'FAIL', 'an icon button, named “Bigger map”; it becomes “Bigger info” when the map is big')
    tue, wed = D['DAYS'][3], D['DAYS'][4]
    chk('The plan: Tuesday has one plan (American Village), and Wednesday ends with the sunset at Umikaji Terrace', 'OK' if (not tue.get('planb') and wed['steps'][7][11] == 'umikaji' and wed['steps'][8][11] == 'condo' and '17:40' in wed['steps'][7][9]) else 'FAIL', '%d steps on Tuesday, %d on Wednesday; the terrace is step %d' % (len(tue['steps']), len(wed['steps']), [x[11] for x in wed['steps']].index('umikaji') + 1 if any(x[11] == 'umikaji' for x in wed['steps']) else 0))
    try:
        g = open(os.path.join(os.path.dirname(SRC), 'okinawa-places.html'), encoding='utf-8').read()
        bars = re.findall(r'class="pbar" data-day="(\d)"', g)
    except OSError:
        bars = []
    want = [str(i) for i, d in enumerate(D['DAYS'], 1) if d.get('planb')]
    chk('Picture guide: a day with two plans shows one at a time (a switch on day %s)' % ', '.join(want), 'OK' if bars == want else 'FAIL', 'switches found on days %s' % (', '.join(bars) or 'none'))
    try:
        n = len(open(CHAT_PAGE, encoding='utf-8').read())
    except OSError:
        n = -1
    chk('Chat page: %s characters, under the %d the chat is given room for' % ('{:,}'.format(n) if n >= 0 else 'missing', CHAT_LIMIT), 'OK' if 0 <= n < CHAT_LIMIT else 'FAIL', 'the page is passed to the chat whole, so it has to stay below its limit')


def run(verbose=True):

    del ROWS[:]
    grid = tk02_grid()
    YM, YS = yui_table(RAIL['ゆいレール']), yui_table(RAIL['ゆいレール (from Shuri)'])
    YA = yui_table('https___www.yui-rail_co_jp_routemap_asahibashi_')
    for di, plan, j, s, rs in rides():
        ctx = 'Day %d%s step %d' % (di, ' Plan B' if plan == 'b' else '', j + 1)
        if s[5] in ('bus', 'rail') and not rs and s[11] != 'kinenkoen':
            chk(ctx + ' (%s)' % s[4][:34], 'CHECK', 'a %s step without a ride card' % s[5])
        for r in rs:
            if r['no'] in KFILE:
                kotsu_check(ctx, r)
            elif r['no'] == 'TK02':
                tk02_check(ctx, r, grid)
            elif r['no'] in RAIL:
                yui_check(ctx, r, YM, YS, YA)
    yanbaru_check()
    phrase_checks()
    pay_checks()
    hours_checks()
    later_bus_checks()
    link_checks()
    stop_checks()
    yui_signs_check()
    shape_checks()
    tour_checks()
    notes_checks()



    try:
        walk_checks(json.load(open(os.path.join(SRC, 'walklegs.json'), encoding='utf-8')))
    except Exception as e:  # noqa: BLE001
        chk('walklegs.json', 'skip', str(e)[:60])
    if verbose:
        for name, status, detail in ROWS:
            print('%-5s %-78s %s' % (status, name[:78], detail[:110]))
        n = lambda st: sum(1 for x in ROWS if x[1] == st)  # noqa: E731
        print('--- checks: %d OK, %d FAIL, %d CHECK, %d est./skip' % (n('OK'), n('FAIL'), n('CHECK'), n('est.') + n('skip')))
    return ROWS


# ------------------------------------------------------------------ phrasebook (phrases.py): every phrase has Japanese, an alphabet spelling (ASCII only) and a meaning
def phrase_checks():
    try:
        sp_ = importlib.util.spec_from_file_location('phrases', os.path.join(SRC, 'phrases.py'))
        ph = importlib.util.module_from_spec(sp_)
        sp_.loader.exec_module(ph)
    except Exception as e:  # noqa: BLE001
        chk('Phrasebook', 'skip', str(e)[:60])
        return
    n, bad, ja = 0, [], set()
    for k, en, jp, items in ph.GROUPS:
        for p in items:
            n += 1
            if not (p['ja'] and p['romaji'] and p['en']):
                bad.append(k + ': empty field')
            if not p['romaji'].isascii() or not re.search(r'[A-Za-z]', p['romaji']):
                bad.append('%s: the spelling of %s is not plain alphabet' % (k, p['ja']))
            if re.search(r'[\u3040-\u30ff]', p['en']):
                bad.append('%s: kana in the English of %s' % (k, p['ja']))
            ja.add(p['ja'])
    stops = 0
    for stop, rm in ph.STOP_ROMAJI.items():
        stops += 1
        if not rm.isascii():
            bad.append('stop %s: spelling is not plain alphabet' % stop)
        for p in ph.expand(dict(g=['bus'], st=[stop, rm, 'the stop']))[:2]:          # the two bus phrases filled with this stop
            if not p['romaji'].isascii() or rm not in p['romaji']:
                bad.append('the bus phrase for %s is wrong: %s' % (stop, p['romaji']))
    chk('Phrasebook: %d phrases in %d groups' % (n, len(ph.GROUPS)), 'OK' if not bad else 'FAIL', '; '.join(bad[:4]) or 'each has Japanese, an alphabet spelling (plain ASCII) and an English meaning')
    chk('Phrasebook: %d bus stops spelled for the two bus phrases' % stops, 'OK' if not bad else 'FAIL', '; '.join(bad[:4]) or 'every stop a bus step of the plan asks for is spelled in plain ASCII, and the two phrases are filled with it')


# ------------------------------------------------------------------ how fares are paid (days_data.PAY): every ride carries a pay class, and the class fits the route
def pay_checks():
    """The class of each ride is compared with the cashless-payment table of kotsu-okinawa.org (report E, section B2):
    transit IC cards (Suica, PASMO) on the monorail and the Yanbaru Express Bus only; contactless bank cards on the monorail,
    the Yanbaru Express Bus and buses 28, 29 and 228; everything else in this plan (5, 83, 54, 82, 89, TK02) is cash."""
    P = D.get('PAY', {})
    expect = {'ゆいレール': ('rail',), 'やんばる急行バス': ('yan',), 'TK02': ('tk',), '5': ('n5',), '28': ('ob', 'ob1'), '29': ('ob', 'ob1'), '228': ('ob', 'ob1'),
              '83': ('bus',), '54': ('bus',), '82': ('bus',), '89': ('bus',)}
    n, bad = 0, []
    for di, plan, j, s, rs in rides():
        for r in rs:
            n += 1
            pc, t = r.get('pc'), P.get(r.get('pc'), '')
            if pc not in expect.get(r['no'], ()):
                bad.append('Day %d%s step %d: bus %s is class %s' % (di, ' Plan B' if plan == 'b' else '', j + 1, r['no'], pc))
            if not t:
                bad.append('bus %s: no pay text' % r['no'])
                continue
            suica = r['no'] in ('ゆいレール', 'やんばる急行バス')
            if suica and 'Suica' not in t:
                bad.append('bus %s takes Suica but its card does not say so' % r['no'])
            if not suica and 'No Suica' not in t:
                bad.append('bus %s takes no Suica but its card does not say so' % r['no'])
            if r['no'] in ('28', '29', '228'):
                over = int(r['fare'].strip('¥').replace(',', '')) > 1000
                if (pc == 'ob1') != over:
                    bad.append('bus %s fare %s: the note about the bill slot is %s' % (r['no'], r['fare'], 'missing' if over else 'wrong'))
    chk('Paying: %d rides, each with its way of paying' % n, 'OK' if not bad else 'FAIL', '; '.join(bad[:4]) or 'monorail and Yanbaru Express Bus: card, Suica or PASMO; buses 28 and 29: exact cash or contactless card; 5, 83, 54, 82, 89, TK02: exact cash; every card says whether Suica works')


if __name__ == '__main__':
    rows_ = run()
    sys.exit(1 if any(x[1] == 'FAIL' for x in rows_) else 0)

