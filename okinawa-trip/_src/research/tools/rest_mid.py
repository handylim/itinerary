

# ------------------------------------------------------------------ real geometry for every leg
# walklegs.json comes from legs_extra.py: walking routes (FOSSGIS foot router), the monorail alignment (OSM), the
# ferry line (OSM) and the bus / coach road lines (OSRM). Keys encode day, plan and step: d6a4_x = day 6, plan A, step 4.
import html as _h
import importlib.util
_sp = importlib.util.spec_from_file_location('legs_extra', os.path.join(TRIP, 'legs_extra.py'))
_lx = importlib.util.module_from_spec(_sp)
_sp.loader.exec_module(_lx)
LX = _lx.load()
R.update(LX)
for _k in LX:
    _m = re.match(r'd(\d)([ab])(\d)_', _k)
    _S = DAYS[int(_m.group(1)) - 1]['steps'] if _m.group(2) == 'a' else DAYS[int(_m.group(1)) - 1]['planb']['steps']
    _S[int(_m.group(3))][6] = _k
CONDO = DAYS[0]['steps'][2]
ORIGIN = list(CONDO[1:3][::-1])                       # a leg into the first stop of a day starts at the apartment (lon, lat)


def leg_origin(S, j):
    """Where the leg into step j starts: the previous stop, or the apartment for the first stop of a day."""
    s = S[j - 1] if j > 0 else None
    return [s[2], s[1]] if s else ORIGIN


USED = sorted({s[6] for d in DAYS for s in d['steps'] + d.get('planb', {}).get('steps', []) if s[6]})
LEGS = {}
for k in USED:
    pts = dp([tuple(p) for p in R[k]['coords']], 0.0011)
    out, px, py = [], 0, 0
    for lon, lat in pts:
        x, y = round((lon - OX) * STEP), round((lat - OY) * STEP)
        out.append([x - px, y - py])
        px, py = x, y
    LEGS[k] = out


def steps_js(steps):
    return [list(s[:11]) + [s[11] if len(s) > 11 else None] for s in steps]


# ------------------------------------------------------------------ places: Google Maps links, Japanese names, photos
PLACES = json.load(open(os.path.join(TRIP, 'places.json'), encoding='utf-8'))
PHOTOS = json.load(open(os.path.join(TRIP, 'photos.json'), encoding='utf-8'))


def esc(x):
    return _h.escape(str(x), quote=True)


def P(s):
    return PLACES.get(s[11]) if len(s) > 11 and s[11] else None


def full(s):
    """'English name（日本語）'"""
    p = P(s)
    return s[4] + ('（%s）' % p['ja'] if p and p.get('ja') else '')


def gmap(s):
    """Link to the actual place (Google Maps place page), else the position."""
    p = P(s)
    return p['url'] if p and p.get('url') else gm(s[1], s[2])


def gm(lat, lon):
    return 'https://www.google.com/maps/search/?api=1&query=%s,%s' % (lat, lon)


def photos(s):
    p = P(s)
    return PHOTOS.get(s[11], []) if p else []


MODE = {'walk': ['Walk', 'var(--muted-foreground)'], 'rail': ['Monorail', 'var(--chart-2)'], 'bus': ['Bus', 'var(--chart-4)'],
        'tour': ['Tour coach', 'var(--chart-4)'], 'ferry': ['Ferry', 'var(--chart-5)'], 'taxi': ['Taxi', 'var(--muted-foreground)'], 'start': ['Start', 'var(--foreground)']}

BOOK = [
    ('Shuri Castle main-hall ticket', 'Sun 13 Dec, aim for the 12:00 slot', 'Timed online reservation, free with the ¥1,000 ticket. Slots are on sale now and mid-December will go.'),
    ('North day, Mon 14 Dec', 'coach tour or express bus', 'C-course coach (about ¥7,480, aquarium ticket included, book by 23:00 the day before) or no booking at all with the Yanbaru Express Bus (¥1,850 each way).'),
    ('Kerama fast boat, Queen Zamami', 'Wed 16 Dec', 'Book now: reservations are open. Tomari 09:00 out, Zamami 16:20 back (December timetable confirmed), ¥3,950 each way.'),
    ('Late check-in at the apartment', 'Sat 12 Dec', 'Condominio Makishi Annesso: arrival about 20:50. Confirm how the door code or key box works.'),
    ('Visit Japan Web', 'before you fly', 'Immigration and customs QR in one place. Free.'),
]
STAY = ('Condominio Makishi Annesso (コンドミニオ マキシ アネッソ), booked for the five nights: 21 apartment-style rooms three minutes from Makishi station, '
        'right on Kokusai-dori, each with a kitchen and a washer-dryer. That position does most of the work: the monorail for the airport, Shuri and the south, '
        'a 15-minute walk to the ferry pier, buses to Shikinaen from the Asato stop, and the market, the pottery lane and the night arcade on foot. '
        'Check-out is 10:00 on Thursday, so the bags go into a coin locker at Makishi station (large ¥800, extra-large ¥1,000).')
KNOW = [
    ('Weather', 'Around 21 °C by day and 17 °C at night, with a cool north-easterly wind: bring a light jacket. Sunset about 17:35\u201317:40; dark by 18:00.'),
    ('Closed on your dates', 'Prefectural Museum on Mon 14 · Shikinaen and Fukushuen on Wed 16 · Shuri Soba on Sun and Thu · Makishi market on the 4th Sunday (27 Dec) · Sefa-utaki\u2019s inner ground (works until 5 Jan) · No whale-watching trips until 19 Dec.'),
    ('Money', 'Carry cash for the Peace museum (¥300), arcade bars and small eateries. IC cards and contactless cards work on the monorail, the Yanbaru Express Bus and Naha buses.'),
    ('Getting around', 'Monorail inside Naha (airport to Makishi ¥320 and 16 min, Makishi to Shuri ¥290). Naha city buses are a flat ¥280. Yanbaru Express Bus ¥1,850 to the aquarium. Buses 54/83, 82 and 89 for the south.'),
    ('Tax-free', 'Pay the tax-inclusive price, then get customs confirmation at departure before bag drop; the store refunds afterwards.'),
    ('Budget', 'Roughly ¥42,000 per person for the five days excluding hotel and flights: about ¥25,000 of fixed costs (coach or bus and aquarium, boats, tickets, local buses), the rest food.'),
]
days_js = []
for i, d in enumerate(DAYS):
    o = dict(date=d['date'], title=d['title'], v=d['v'], sum=d['sum'], steps=steps_js(d['steps']))
    if d.get('alt'):
        o['alt'] = d['alt']
    if d.get('planb'):
        o['planb'] = dict(title=d['planb']['title'], sum=d['planb']['sum'], steps=steps_js(d['planb']['steps']))
    days_js.append(o)

P_ = OUT + '/maps'
imgs = ''
for v in VIEWS:
    imgs += '<img class="base lt %s" src="%s/base-%s-light.png" alt="">\n<img class="base dk %s" src="%s/base-%s-dark.png" alt="">\n' % (v, P_, v, v, P_, v)
book_html = ''.join('<li><b>%s</b><span class="when">%s</span><span>%s</span></li>' % b for b in BOOK)
know_html = ''.join('<li><b>%s</b><span>%s</span></li>' % k for k in KNOW)


def js(o):
    return json.dumps(o, ensure_ascii=False, separators=(',', ':'))


# one walk for every output below
def walk():
    for di, d in enumerate(DAYS, 1):
        for plan, S in (('a', d['steps']), ('b', d.get('planb', {}).get('steps', []))):
            for j, s in enumerate(S):
                yield di, d, plan, S, j, s


# keys of the places actually used, with their Japanese names, links and photos (one line each so the chat page stays readable)
used_places = sorted({s[11] for di, d, plan, S, j, s in walk() if len(s) > 11 and s[11]})
META = {k: {'ja': PLACES[k].get('ja', ''), 'url': PLACES[k].get('url', '')} for k in used_places}
PH = {k: [dict(src=p['src'], page=p['page'], a=p['artist'], l=p['lic'], lu=p['licurl']) for p in PHOTOS.get(k, [])] for k in used_places if PHOTOS.get(k)}


def photo_html(s, cls=''):
    """Figure for the first photo of the step's place, with the licence line."""
    ph = photos(s)
    if not ph:
        return ''
    p = ph[0]
    return '<figure class="photo %s"><img src="%s" alt="%s" loading="lazy"><figcaption>Photo: <a href="%s" target="_blank" rel="noopener">%s</a> · %s</figcaption></figure>' % (
        cls, p['src'], esc(s[4]), p['page'], esc(p['artist'] or 'Wikimedia Commons'), esc(p['lic']))


lines = ['var V=' + js(VIEWS) + ';', 'var OX=' + str(OX) + ',OY=' + str(OY) + ',ST=' + str(int(STEP)) + ';', 'var L={};']
for k in USED:
    lines.append("L[%s]=%s;" % (js(k), js(LEGS[k])))
lines.append('var D=[];')
for i, d in enumerate(DAYS):
    lines.append('D[%d]=%s;' % (i, js(dict(date=d['date'], title=d['title'], v=d['v'], sum=d['sum'], alt=d.get('alt', '')))))
    lines.append('D[%d].s=[];' % i)
    for j, stp in enumerate(d['steps']):
        lines.append('D[%d].s[%d]=%s;' % (i, j, js(steps_js([stp])[0])))
    if d.get('planb'):
        lines.append('D[%d].b=%s;' % (i, js(dict(title=d['planb']['title'], sum=d['planb']['sum']))))
        lines.append('D[%d].b.s=[];' % i)
        for j, stp in enumerate(d['planb']['steps']):
            lines.append('D[%d].b.s[%d]=%s;' % (i, j, js(steps_js([stp])[0])))
lines.append('var META={};')
for k, v in META.items():
    lines.append('META[%s]=%s;' % (js(k), js(v)))
lines.append('var PH={};')
for k, v in PH.items():
    lines.append('PH[%s]=%s;' % (js(k), js(v)))
data = '\n'.join(lines) + '\nvar MODE=' + js(MODE) + ',VL=' + js(VLABEL) + ';'
assert max(len(l) for l in lines) < 1900, max(len(l) for l in lines)
