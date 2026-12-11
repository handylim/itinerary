#!/usr/bin/env python3
"""Okinawa, 12-17 Dec 2026, car-free: one data file -> chat page, live map page, GeoJSON, KML and Markdown."""
import json, math, os, re, runpy, subprocess, tempfile, urllib.parse
import html as _h
import importlib.util

TRIP = os.path.dirname(os.path.abspath(__file__))                      # this folder holds every source file
OUT = os.path.dirname(TRIP)                                              # the trip folder with the deliverables
MAPS = OUT + '/maps'
os.makedirs(MAPS, exist_ok=True)


def J(n):
    return json.load(open(os.path.join(TRIP, n), encoding='utf-8'))


def js(o):
    return json.dumps(o, ensure_ascii=False, separators=(',', ':'))


VIEWS = {
    'overview': [127.25, 26.075, 128.26, 26.755], 'north': [127.47, 26.19, 128.281, 26.735], 'south': [127.60, 26.08, 127.853, 26.25],
    'west': [127.712, 26.290, 127.790, 26.428], 'naha': [127.612, 26.150, 127.771, 26.257], 'downtown': [127.669, 26.2040, 127.705, 26.2282]}
VLABEL = {'overview': 'Okinawa, south and centre', 'north': 'North and central Okinawa', 'south': 'South Okinawa', 'west': 'West coast: Chatan and Yomitan',
          'naha': 'Naha', 'downtown': 'Central Naha'}

# route geometry lives in walklegs.json (built by legs_extra.py); R is filled from it below
R = {}
OX, OY, STEP = 127.0, 25.9, 1e4


def dp(pts, tol):
    kx = math.cos(math.radians(26.4))

    def d(p, a, b):
        ax, ay, bx, by = a[0] * kx, a[1], b[0] * kx, b[1]
        dx, dy = bx - ax, by - ay
        L = dx * dx + dy * dy
        t = 0 if L == 0 else max(0, min(1, ((p[0] * kx - ax) * dx + (p[1] - ay) * dy) / L))
        return math.hypot(p[0] * kx - (ax + t * dx), p[1] - (ay + t * dy))

    def rec(p):
        if len(p) < 3:
            return p
        i = max(range(1, len(p) - 1), key=lambda k: d(p[k], p[0], p[-1]))
        return rec(p[:i + 1])[:-1] + rec(p[i:]) if d(p[i], p[0], p[-1]) > tol else [p[0], p[-1]]
    return rec(pts)


# steps: view, lat, lon, time, title, how you arrive, route leg, duration, cost, text, tip, place, rides
# rides (optional): list of bus rides, each with the route number, the destination sign, the boarding and alighting stop, times and fare

# the itinerary itself lives in days_data.py (shared with legs_extra.py), so both always see the same stops
_D = runpy.run_path(os.path.join(TRIP, 'days_data.py'))
W, RL, B, T, F, TX, ST = _D['W'], _D['RL'], _D['B'], _D['T'], _D['F'], _D['TX'], _D['ST']
DAYS = _D['DAYS']

# ------------------------------------------------------------------ phrasebook: Japanese to say or to show (phrases.py)
_ps = importlib.util.spec_from_file_location('phrases', os.path.join(TRIP, 'phrases.py'))
PHB = importlib.util.module_from_spec(_ps)
_ps.loader.exec_module(PHB)
for _d in DAYS:
    for _S in (_d['steps'], _d.get('planb', {}).get('steps', [])):
        for _j, _s in enumerate(_S):
            if len(_s) == 12:
                _s.append(None)                       # the rides slot, so that the phrases always sit at index 13
            _nx = _S[_j + 1] if _j + 1 < len(_S) else None
            _s.append(PHB.spec_for(_s, (_nx[12] if _nx and len(_nx) > 12 else None) or ()))
_gl = ['PHR.names=%s;' % js({k: PHB.G[k][0] for k in PHB.ORDER}), 'PHR.g=PHR.g||{};']
for _k, _items in PHB.js_groups().items():                  # one phrase per line: the chat pages have a line-length limit
    _gl.append('PHR.g["%s"]=[' % _k)                        # an array literal, a phrase per line (shorter than a push per phrase)
    _gl += [js(_it) + ',' for _it in _items]
    _gl.append('];')
PHR_JS = PHB.PHR_JS + '\n' + '\n'.join(_gl)

# ------------------------------------------------------------------ what a guide would point out (tourguide.py)
# Index 14 of a step holds the notes of that stop (or None), the way index 13 holds its phrases.
_tg = importlib.util.spec_from_file_location('tourguide', os.path.join(TRIP, 'tourguide.py'))
TGM = importlib.util.module_from_spec(_tg)
_tg.loader.exec_module(TGM)
TOUR = TGM.TOUR
for _di, _d in enumerate(DAYS, 1):
    for _plan, _S in (('a', _d['steps']), ('b', _d.get('planb', {}).get('steps', []))):
        for _j, _s in enumerate(_S):
            _s.append(TOUR.get('d%d%s%d' % (_di, _plan, _j)))


def tour(s):
    """The notes of a step (a dict) or None."""
    return s[14] if len(s) > 14 else None


def phr_fill(page):
    """Put the shared phrasebook code (style, full-screen card, script) into a page template."""
    return (page.replace('__PHR_CSS__', PHB.PHR_CSS + COPY_CSS).replace('__PHR_HTML__', PHB.PHR_HTML)
            .replace('__PHR_JS__', PHR_JS + '\n' + copy_js()))

COPY_CSS = r'''
/* by every place name: two icon buttons (the route from where you are, and copy the name); 44 px square on a phone, 36 px with a mouse */
.nm,#stitle{--ibs:44px;--ibg:6px;display:flex;align-items:center;gap:8px}
.nm>a,.nm>.t,#stitle>a:first-child,#stitle>.t{flex:1;min-width:0;position:relative;text-wrap:balance}
/* the name itself opens the place in Google Maps: its hit area reaches 44 px even on a one-line title */
.nm>a::after,.nm>.t::after,#stitle>a:first-child::after,#stitle>.t::after{content:'';position:absolute;left:0;right:0;top:-12px;bottom:-12px}
.acts{display:flex;gap:var(--ibg);flex:none;position:relative;z-index:3}
.ib{position:relative;flex:none;display:flex;align-items:center;justify-content:center;gap:6px;box-sizing:border-box;width:var(--ibs);height:var(--ibs);padding:0;border-radius:12px;border:1px solid var(--border,#dfe2e7);background:var(--card,#fff);color:var(--foreground,#1a1c21);text-decoration:none;cursor:pointer;font:inherit;font-size:.82rem;font-weight:600;line-height:1;white-space:nowrap;touch-action:manipulation;-webkit-tap-highlight-color:transparent;transition:width .16s ease,margin-left .16s ease,background-color .12s,border-color .12s,color .12s}
.ib svg,.howto i.ic svg{fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
.ib svg{width:22px;height:22px;display:block;flex:none}
.ib:active{background:var(--muted,#f1f2f4)}
/* after a tap the copy button grows over its neighbour and says what happened: nothing else on the card moves or is covered */
.cp.ok,.cp.no{width:calc(2*var(--ibs) + var(--ibg));margin-left:calc(-1*(var(--ibs) + var(--ibg)));z-index:2;color:#fff}
.cp.ok{border-color:#178052;background:#178052}
.cp.no{border-color:#c23b3b;background:#c23b3b}
.lk{display:flex;align-items:center;justify-content:center;min-height:44px;box-sizing:border-box;padding:0 14px;font-size:.8rem;line-height:1.2;border-radius:12px;border:1px solid var(--border,#dfe2e7);background:var(--card,#fff);color:var(--foreground,#1a1c21);text-decoration:none;white-space:nowrap;touch-action:manipulation;-webkit-tap-highlight-color:transparent}
.lk:active{background:var(--muted,#f1f2f4)}
.rlk{grid-column:2;min-width:0}
.rlk .lk{width:100%}
.howto i.ic{width:16px;height:16px;margin-right:5px;vertical-align:-3px;background:none;border-radius:0}
.howto i.ic svg{width:16px;height:16px;display:block}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
/* the guide's notes on a card: what the guide says on arrival, then what to look for (the heading of the list is written here, once).
   Three pages, two sets of colour names: the gallery has --foreground and --muted-foreground, the live map --fg and --muted, so each is tried in turn. */
.tg{--tg-fg:var(--foreground,var(--fg,#1a1c21));--tg-mut:var(--muted-foreground,var(--muted,#5f6672));--tg-acc:var(--chart-4,var(--bus,#b7791f));
  margin:2px 0 0;padding:9px 11px 10px;border-radius:11px;background:rgba(128,128,128,.14);font-size:.86rem;line-height:1.5;color:var(--tg-mut)}
.tg-s{margin:0 0 6px;color:var(--tg-fg);font-weight:600}
.tg ul{margin:0;padding-left:18px;list-style:disc outside}
.tg ul::before{content:"Look for";display:block;font-size:.64rem;font-weight:600;letter-spacing:.07em;text-transform:uppercase;color:var(--tg-mut);margin:0 0 3px}
.tg li{margin:5px 0;padding-left:2px}
.tg li::marker{color:var(--tg-acc)}
.tg li b{color:var(--tg-fg);font-weight:600}
.tg[hidden]{display:none}
/* a finger, not a mouse: the phrasebook's section headers are 44 px high (each page adds its own controls below) */
@media (pointer:coarse){.phr>summary{min-height:44px}.pbwrap>summary{min-height:44px;padding:13px 0}}
@media (hover:hover) and (pointer:fine){.nm,#stitle{--ibs:36px}.ib{border-radius:10px}.ib svg{width:20px;height:20px}.lk{min-height:34px;font-size:.76rem;padding:0 12px}.ib:hover,.lk:hover{background:var(--muted,#f1f2f4)}}
'''
COPY_JS = r'''/* the buttons by every place name: the arrow opens the route from where you are in Google Maps; the copy button puts the name
   (English and Japanese) on the clipboard and turns into a green "Copied" pill. The copy runs inside the tap: first through a
   selected text field (works in every Safari, also when the page is not opened as a secure page), then through the clipboard API
   when that is refused. UIK.rideMap is a ride's own leg, boarding stop to alighting stop: its departures and the alternatives. */
(function(){
  var IC={copy:'__ICO_COPY__',nav:'__ICO_NAV__',check:'__ICO_CHECK__',x:'__ICO_X__'};
  function esc(x){return String(x).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});}
  function icon(b){b.innerHTML=b.classList.contains('cp')?IC.copy:IC.nav;if(!b.getAttribute('aria-label'))b.setAttribute('aria-label',b.classList.contains('cp')?'Copy the name':'Directions from where you are');}   /* the chat page leaves the names of the two buttons to the script */
  function fill(){var L=document.querySelectorAll('.ib');for(var i=0;i<L.length;i++)if(!L[i].firstChild)icon(L[i]);}   // the picture guide's buttons are drawn here
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',fill);else fill();
  function nameOf(b){if(b.getAttribute('data-copy'))return b.getAttribute('data-copy');var n=b.closest('.nm')||b.closest('#stitle'),e=n?n.querySelector('a,.t'):null;return e?e.textContent:'';}
  function bySelection(t){var ta=document.createElement('textarea'),ok=false;ta.value=t;ta.setAttribute('readonly','');ta.setAttribute('aria-hidden','true');ta.style.cssText='position:fixed;top:0;left:-9999px;width:1px;height:1px;opacity:.01;font-size:16px';document.body.appendChild(ta);
    try{ta.focus();ta.setSelectionRange(0,t.length);ok=!!(document.execCommand&&document.execCommand('copy'));}catch(e){ok=false;}document.body.removeChild(ta);return ok;}
  function say(t){var l=document.getElementById('uiklive');if(!l){l=document.createElement('div');l.id='uiklive';l.className='sr';l.setAttribute('aria-live','polite');document.body.appendChild(l);}l.textContent=t;}
  function mark(b,ok){clearTimeout(b._t);b.classList.remove('ok','no');b.classList.add(ok?'ok':'no');b.innerHTML=ok?IC.check+'<span>Copied</span>':IC.x+'<span>Failed</span>';
    say(ok?'Copied':'Copy failed. Touch and hold the name to copy it.');
    b._t=setTimeout(function(){b.classList.remove('ok','no');icon(b);},ok?1500:2600);}
  document.addEventListener('click',function(e){var b=e.target.closest?e.target.closest('.cp'):null;if(!b)return;var t=nameOf(b),C=navigator.clipboard;e.preventDefault();e.stopPropagation();
    if(bySelection(t)){mark(b,true);return;}
    if(C&&C.writeText){C.writeText(t).then(function(){mark(b,true);},function(){mark(b,false);});}else{mark(b,false);}});
  function ll(p){return p[0].toFixed(6)+'%2C'+p[1].toFixed(6);}
  window.UIK={
    acts:function(s){var k=s.length>11?s[11]:null,m=(k&&window.META&&window.META[k])?window.META[k]:null,t=s[4]+((m&&m.ja)?'（'+m.ja+'）':'');
      return '<span class="acts"><a class="ib" href="'+this.dirTo(s)+'" target="_blank" rel="noopener" aria-label="Directions from where you are" title="Directions from where you are, in Google Maps">'+IC.nav+'</a>'
        +(m?'<button type="button" class="cp ib" data-copy="'+esc(t)+'" aria-label="Copy the name" title="Copy the name">'+IC.copy+'</button>':'')+'</span>';},
    dirTo:function(s){return 'https://www.google.com/maps/dir/?api=1&destination='+ll([s[1],s[2]])+'&travelmode='+(s[5]==='walk'?'walking':'transit');},
    rideMap:function(x,s){var al=x.al||[s[1],s[2]];return x.bo?'https://www.google.com/maps/dir/?api=1&origin='+ll(x.bo)+'&destination='+ll(al)+'&travelmode=transit':'';},
    rideLink:function(x,s){var u=this.rideMap(x,s);return u?'<span class="rlk"><a class="lk" href="'+u+'" target="_blank" rel="noopener">'+(x.no==='ゆいレール'?'Train times':'Bus times')+' in Google Maps ↗</a></span>':'';},
    /* the guide's notes of a step (field 14) into the panel of a map page; nothing is shown when the step has none */
    tgHTML:function(t){return '<p class="tg-s">'+esc(t.s)+'</p><ul>'+t.l.filter(function(b){return b[3]!=='x';}).map(function(b){return '<li><b>'+esc(b[0])+'</b> '+esc(b[1])+'</li>';}).join('')+'</ul>';},
    tgFill:function(el,s){if(!el)return;var t=s&&s.length>14?s[14]:null;if(!t){el.hidden=true;el.innerHTML='';return;}el.innerHTML=this.tgHTML(t);el.hidden=false;}
  };
  /* the chat page writes no phrase section per step by hand: each card of a step that has phrases gets its shell here, from the step's key */
  if(document.querySelectorAll){[].forEach.call(document.querySelectorAll('section.day'),function(sec){var k0='d'+sec.getAttribute('data-day')+(sec.getAttribute('data-plan')||'a');[].forEach.call(sec.querySelectorAll('article.place'),function(c,j){
    if(c.querySelector('details.phr')||!window.PHR||!PHR.s||!PHR.s[k0+j])return;var d=document.createElement('details');d.className='phr';d.setAttribute('data-k',k0+j);var b=c.querySelector('.body'),a=c.querySelector('.tip')||c.querySelector('.tg')||c.querySelector('.rides')||c.querySelector('.txt');
    if(b)b.insertBefore(d,a?a.nextSibling:null);});});}
})();
'''


def copy_js():
    """The shared script, with the icons of the buttons filled in."""
    out = COPY_JS
    for k, v in (('__ICO_COPY__', ICO_COPY), ('__ICO_NAV__', ICO_NAV), ('__ICO_CHECK__', ICO_CHECK), ('__ICO_X__', ICO_X)):
        out = out.replace(k, v)
    return out

# the icons of the buttons by a place name (outline style on a 24 px grid)
_SVG = '<svg viewBox="0 0 24 24">%s</svg>'          # colour and line width come from the style sheet (currentColor)
ICO_COPY = _SVG % '<rect x="9" y="9" width="13" height="13" rx="2"/><path d="M5 15H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v1"/>'
ICO_NAV = _SVG % '<polygon points="12 2.5 19.5 21 12 16.8 4.5 21 12 2.5"/>'
ICO_CHECK = _SVG % '<path d="m4.5 12.5 5 5 10-11"/>'
ICO_X = _SVG % '<path d="M6 6l12 12M18 6 6 18"/>'

# ------------------------------------------------------------------ real geometry for every leg
# walklegs.json comes from legs_extra.py: walking routes (FOSSGIS foot router), the monorail alignment (OSM) and the
# bus / coach road lines (OSRM). Keys encode day, plan and step: d6a4_x = day 6, plan A, step 4.
_sp = importlib.util.spec_from_file_location('legs_extra', os.path.join(TRIP, 'legs_extra.py'))
_lx = importlib.util.module_from_spec(_sp)
_sp.loader.exec_module(_lx)
LX = _lx.load()
R.update(LX)
for _k in LX:
    _m = re.match(r'd(\d+)([ab])(\d+)_', _k)
    _S = DAYS[int(_m.group(1)) - 1]['steps'] if _m.group(2) == 'a' else DAYS[int(_m.group(1)) - 1]['planb']['steps']
    _S[int(_m.group(3))][6] = _k
CONDO = DAYS[0]['steps'][2]
ORIGIN = list(CONDO[1:3][::-1])                       # a leg into the first stop of a day starts at the apartment (lon, lat)


def steps_js(steps):
    """The step as the pages see it: 12 fixed fields, the rides (or null), the phrases and the guide's notes (or null)."""
    return [list(s[:12]) + [(s[12] if len(s) > 12 else None), (s[13] if len(s) > 13 else None), tour(s)] for s in steps]


def plabels(d):
    """Labels of the Plan A / Plan B switch: ('Plan A · coach tour', 'Plan B · aquarium by bus')."""
    pb = d.get('planb', {})
    return pb.get('pa', 'Plan A'), pb.get('pb', 'Plan B')


# ------------------------------------------------------------------ places: Google Maps links, Japanese names, photos
PLACES = json.load(open(os.path.join(TRIP, 'places.json'), encoding='utf-8'))
PHOTOS = json.load(open(os.path.join(TRIP, 'photos.json'), encoding='utf-8'))


def esc(x):
    return _h.escape(str(x), quote=True)


def P(s):
    return PLACES.get(s[11]) if len(s) > 11 and s[11] else None


def rides(s):
    return s[12] if len(s) > 12 and s[12] else []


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


def ll(p):
    return ('%.6f,%.6f' % (p[0], p[1])).replace(',', '%2C')          # 'lat%2Clon', as Google Maps URLs want it


def dir_url(s):
    """Directions to the step's place with no origin: Google Maps starts from the phone's position (walking on a walking step, public transport otherwise)."""
    return 'https://www.google.com/maps/dir/?api=1&destination=%s&travelmode=%s' % (ll((s[1], s[2])), 'walking' if s[5] == 'walk' else 'transit')


def acts_html(s, chat=False):
    """The icon buttons by a place's name in the picture guide: the route from where you are (Google Maps), and copy the name when the
    place is known. The script draws the icons and takes the name to copy from the title, so neither is repeated here; the chat page
    has no tool tips (they only show with a mouse)."""
    a = '<a class="ib" href="%s" target="_blank" rel="noopener" aria-label="Directions from where you are"%s></a>' % (
        dir_url(s), '' if chat else ' title="Directions from where you are, in Google Maps"')
    c = ('<button type="button" class="cp ib" aria-label="Copy the name"%s></button>' % ('' if chat else ' title="Copy the name"')) if P(s) else ''
    return '<span class="acts">%s%s</span>' % (a, c)


def bus_url(r, s):
    """The ride's own leg in Google Maps (boarding stop → alighting stop, public transport): its departures, and the alternatives if it is missed."""
    return ('https://www.google.com/maps/dir/?api=1&origin=%s&destination=%s&travelmode=transit' % (ll(r['bo']), ll(r.get('al') or (s[1], s[2])))) if r.get('bo') else ''


def photos(s):
    p = P(s)
    return PHOTOS.get(s[11], []) if p else []


_si = importlib.util.spec_from_file_location('sayit', os.path.join(TRIP, 'sayit.py'))
_say = importlib.util.module_from_spec(_si)
_si.loader.exec_module(_say)
SAY, NSAY = _say.SAY, _say.NSAY
for _d in DAYS:
    for _s in _d['steps'] + _d.get('planb', {}).get('steps', []):
        for _r in (rides(_s) if len(_s) > 12 and _s[12] else []):
            _r['say'] = SAY[_r['dest']]
            _r['nsay'] = NSAY.get(_r['no'], '')
            _r['bsay'] = _say.STOPSAY.get(_r['board'], '')          # how to say the stop where you board, where the English is not the spelling
            _r['asay'] = _say.STOPSAY.get(_r['alight'], '')


def ride_label(r):
    """'Bus 29' or 'Monorail': how a ride is named in prose (the monorail cards carry ゆいレール as their number)."""
    return 'Monorail' if r['no'] == 'ゆいレール' else 'Bus %s' % r['no']


def pay_text(r):
    """How the fare of a ride is paid (the text of its pay class, from days_data.PAY)."""
    return _D['PAY'].get(r.get('pc'), '')


def ride_text(r):
    bs, as_ = r.get('bsay') or '', r.get('asay') or ''
    return '%s for %s (%s)%s: board at %s (%s) %s, get off at %s (%s) %s. Fare %s. %s.' % (
        ride_label(r), r['dest'], (('say: ' + r['say'] + ', ') if r.get('say') else '') + r['dest_en'], (' · ' + r['via']) if r.get('via') else '',
        r['board'], r['board_en'] + ((', say: ' + bs) if bs else ''), r['dep'], r['alight'], r['alight_en'] + ((', say: ' + as_) if as_ else ''), r['arr'], r['fare'], pay_text(r))


MODE = {'walk': ['Walk', 'var(--muted-foreground)'], 'rail': ['Monorail', 'var(--chart-2)'], 'bus': ['Bus', 'var(--chart-4)'],
        'tour': ['Tour coach', 'var(--chart-4)'], 'ferry': ['Ferry', 'var(--chart-5)'], 'taxi': ['Taxi', 'var(--muted-foreground)'], 'start': ['Start', 'var(--foreground)']}
USED_MODES = [m for m in ('walk', 'rail', 'bus', 'tour') if any(s[5] == m for d in DAYS for s in d['steps'] + d.get('planb', {}).get('steps', []))]
LEGEND = [('walk', 'walk', '#5b6270'), ('rail', 'monorail', '#1d7fd1'), ('bus', 'bus', '#e0961b'), ('tour', 'tour coach', '#b9760a')]
LEGEND = [x for x in LEGEND if x[0] in USED_MODES]

def rich(t):
    """Text of the two lists, for an HTML page: everything escaped, and [label](https://…) kept as a link."""
    return re.sub(r'\[([^\]]+)\]\((https?://[^)\s]+)\)', r'<a href="\2" target="_blank" rel="noopener">\1</a>', esc(t))


KNOW_CHAT = ('Breakfast', 'Taxis', 'Tickets: online or at the gate')     # what the chat page keeps of the notes (the rest is in README.md)
CHAT_OMIT_PLAN_B = False                                                # False: the chat page shows Tuesday's Plan B as well

BOOK = [
    ('Visit Japan Web', 'now, before you fly',
     'Japan’s immigration and customs form, online and free: one QR code for both, and no app. Open [Visit Japan Web](https://services.digital.go.jp/en/visit-japan-web/) and click “Start using the service now” (the form itself is at [vjw.digital.go.jp](https://www.vjw.digital.go.jp/)). '
     'Create an account with your e-mail address → “Your Details”: scan or type your passport → “Register new planned entry/return”: arrival 12/12/2026, airline and flight number, then the apartment: postal code 9000013, OKINAWA, NAHA, MAKISHI 2-7-2-2, CONDOMINIO MAKISHI ANNESSO, phone 0988663030 → “Immigration clearance and Customs declaration”: tourism, 5 days, the yes/no questions → “Display QR Code”. '
     'A screenshot is accepted. At Naha, show the code and your passport at the immigration counter, then scan both at the customs terminal. Everything can be filled in now, and the paper forms are still accepted if the code fails. Only the two government addresses are the real service: nothing to pay.'),
    ('Shuri Castle main-hall ticket', 'Sun 13 Dec, aim for the 12:00 slot',
     'Timed online reservation in 30-minute slots, free with the ¥1,000 ticket: from the castle’s [ticket page](https://oki-park.jp/shurijo/ticket_guide/), whose “購入する” button leads to the booking site Webket (an account is needed). Pay by Visa, Mastercard or JCB with 3-D Secure (debit cards are not recommended) or by PayPay: not at a shop counter. '
     'The QR code is read at the Hoshinmon gate and again at the Seiden entrance, inside your slot; the date and time can be changed free until the day before (a refund only until two days before). Shoes come off inside, so bring a bag for them. Slots are on sale now and mid-December will go. Any slot from 11:00 to 13:00 keeps the day; 11:00 gives the museum a third hour.'),
    ('Churaumi Aquarium ticket', 'Mon 14 Dec · optional',
     '¥2,180 at the gate with your Mastercard, or from about US$12.5 (about ¥2,010 on 9 Dec) on Trip.com: search “Churaumi”, open “Okinawa Churaumi Aquarium”, then Tickets → “Okinawa Churaumi Aquarium Ticket” → Adult → Mon 14 Dec, and pay by “Credit/Debit Card”. The QR code is read at the entrance gate; valid 30 days, no refund. Above US$13.6 (about ¥2,175) it is not worth it.'),
    ('Okinawa World ticket', 'Wed 16 Dec',
     '¥1,800 instead of ¥2,000 on the park’s own web-ticket site (the “WEB前売チケット” link on [gyokusendo.co.jp](https://gyokusendo.co.jp/), in Japanese), free cancellation until 16:00 on the day. Not on Trip.com: about ¥1,890–1,990 there, and its cheaper version has to be exchanged at the ticket counter.'),
    ('Monday needs no booking', 'Mon 14 Dec', 'The Yanbaru Express Bus takes no reservations: pay the driver ¥1,900 as you board, in cash, with a contactless credit card or with Suica.'),
    ('Tuesday needs no booking', 'Tue 15 Dec', 'Bus 29 from the stop outside your door for Zakimi Castle, the pottery village and American Village: ¥1,180 in cash, or tap your contactless card on a bus with the touch sticker.'),
    ('Check-in at the apartment', 'Sat 12 Dec', 'Condominio Makishi Annesso: arrival about 21:00. The Annesso has no front desk: check in at the main building, コンドミニオマキシ, three minutes away, until 23:00.'),
]
SUSHI = [   # asked for on 12 Dec 2026 (report N7): the two sushi places, for the lists of the Markdown file and the extra folder of the KML
    ('sushi_otokomae', '築地男前鮓 国際通り屋台村', 'Tsukiji Otokomae-zushi, Kokusai-dori Yataimura stall 2',
     'Makishi 3-11-17, stall 2 of the food-stall village, 2 minutes from the apartment: 8 seats at a counter, sets of 5 or 8 pieces with Okinawan fish. Monday to Friday 17:00–24:00 (last order 23:30), Saturday and Sunday from 12:00; cards; no reservations, so go early; its listed prices (¥2,200 and ¥3,800) are about two years old.'),
    ('sushi_uozushi', '魚寿司 公設市場総本店', 'Uozushi, main shop by the public market',
     'Matsuo 2-11-11, beside the Makishi Public Market, 7 minutes from the apartment under the arcades: counter seats, a single guest is welcome, the speciality is Okinawan-farmed bluefin tuna. Monday to Thursday and Sunday 16:00–23:00 (last order 22:30), Friday and Saturday 16:00–24:00 (last order 23:00); no fixed closing day; cards; dinner ¥2,000–5,000.'),
]
STAY = ('Condominio Makishi Annesso (コンドミニオ マキシ アネッソ), booked for the five nights: 21 apartment-style rooms two minutes from Makishi station, '
        'right on Kokusai-dori, each with a kitchenette and a washer-dryer; check-in is at the main building, three minutes away, and check-out by 10:00. That position does most of the work: the monorail for the airport, Shuri and Akamine, '
        'the 牧志 bus stop outside the door for Yomitan and American Village, the Asato stop for Shikinaen, and the market and the pottery lane on foot. '
        'Check-out is 10:00 on Thursday, so the bags go into a coin locker at Makishi station (medium ¥600, large ¥800, extra-large ¥1,000; cashless only).')
KNOW = [
    ('Travelling alone', 'Nothing here needs a second person. Every price is for one, there is no single supplement (the apartment is one unit), '
                         'and the places where you eat are counters: soba shops, the market kitchens, Zakimi Soba and the steak houses. You do not drink alcohol: every evening plan here works with soft drinks, tea or Blue Seal ice cream. '
                         'Violent crime against visitors is rare and Naha stays busy until late, so what needs planning is transport, not safety: each day names its last bus and what follows it, '
                         'dark falls by 18:00, and on roads without a pavement you walk facing the traffic. Keep the phone charged (a small power bank) and the apartment’s address in Japanese for a taxi; '
                         '110 is the police and 119 an ambulance or fire, from any phone.'),
    ('Weather', 'For your dates (forecast of Thu 11 Dec, Japan Meteorological Agency, read again on Sat 12 Dec): warm and humid, 24–26 °C by day and 20–22 °C at night, well above the usual 21 and 17 °C. '
                'Rain late on Sat 12 (50 % in the evening), likely on Sun 13 (80 %) and Mon 14 (80 %); dry and cloudy from Tue 15 to Thu 17 (30, 30 and 40 %). No heavy-rain or typhoon outlook was in force for 13–16 Dec on the 11th. '
                'Take a compact umbrella and shoes that grip, and a light layer for air-conditioned buses; re-check on the evening of the 12th and again on the 15th.'),
    ('Breakfast', 'Three places near the apartment, checked for these dates. Monday 06:45: Hanahana Shoten 花はな商店, the only place near the apartment that serves a proper meal that early (weekdays 6:30–14:00, closed Wednesdays, cash only). '
                  'Tuesday 07:05: Hanahana again, or Potama ポーたま 牧志市場店 from 7:00 (six minutes from the bus stop). Wednesday 07:20: Potama (7:00–20:00 every day, cash). '
                  'For a late morning, まちぐゎー食堂 道頓堀 on the market’s second floor opens at 8:00 (cards accepted). Back-ups: Dontei どん亭 牧志店, open 24 hours six minutes away, and the FamilyMart by Makishi station (107 m, 24 hours). '
                  'Don Quijote on Kokusai-dori is shut at 7:00 (it opens at 9:00), and no bakery or café near the apartment opens early.'),
    ('Taxis', 'Yes, you can get one, but arrange it by app: before the trip install DiDi (the most cars in Okinawa, English, cash in the car or a card in the app), Uber and GO, and register your Mastercard debit card in each to see that it is accepted (in GO a card is compulsory: an account on a foreign number cannot pay the driver). '
              'Without an app: the taxi stand at Makishi station, or ask the staff where you are to phone one, which is normal at the sights (about a ¥300 dispatch fee). By phone, from a Japanese number: Okito 098-946-5005 (English line 0120-23-5477), MK 098-969-5400. '
              'Fares since 24 Aug 2026: ¥650 for the first 1.65 km, then ¥100 per 350 m, plus 20% from 22:00 to 05:00. Cash always; cards depend on the firm, so ask before getting in. '
              'Rough cost to the apartment: Kenchō-kitaguchi ¥650–850, Naminoue shrine ¥950–1,250, Shikinaen (to Makishi station) ¥1,150–1,550, the airport ¥1,950–2,550, American Village ¥4,850–5,750, Himeyuri ¥5,450–6,100, Zakimi ¥8,250–9,400, '
              'and the aquarium ¥26,800–28,500 for two to two and a half hours, the worst case of Monday, where the 17:22 bus 117 comes first. Up to Umikaji Terrace from Akamine station, 3.7 km and about 10 minutes: about ¥1,250–1,450 by the rule above, paid in cash; order the car on the app as the train leaves Asahibashi.'),
    ('Tickets: online or at the gate', 'Only two are cheaper online, and both on the operators’ own sites: Okinawa World ¥1,800 instead of ¥2,000, and the aquarium on Trip.com from about US$12.5 (about ¥2,010) instead of ¥2,180, which is not worth it above US$13.6. '
                                        'Himeyuri saves ¥50 with a booking-site account. Everything else costs the same or is not sold online: Shuri Castle ¥1,000 (book the timed slot: it is the only ticket of the trip that can sell out), the museum ¥530, ¥1,200 or ¥1,700 at the counter, and Tamaudun ¥300, the Peace museum ¥300, Shikinaen ¥400 and Fukushuen ¥200, all four in cash.'),
    ('Closed on your dates', 'Prefectural Museum on Mon 14 · Shikinaen and Fukushuen on Wed 16 · Kintiti Soba on Mon · Shuri Soba on Sun and Thu · Hanahana Shoten on Wed 16 · EIBUN on some days without a fixed pattern (check its Instagram) · '
                             'Sefa-utaki, the whole site (works 1 Nov 2026 to 5 Jan 2027) · Tsuboya pottery museum (renovation until 31 Mar 2027) · No whale-watching trips until 19 Dec. The Makishi market is open every day in December.'),
    ('Money', 'Suica and PASMO work on the monorail and on the Yanbaru Express Bus only: no Okinawa local bus takes them, and the TK02 takes no IC card at all. '
              'Your contactless Mastercard works on the monorail, the Yanbaru Express Bus and buses 28 and 29; on the Yanbaru bus the operator lists credit cards, not debit cards, so keep the ¥1,900 in cash too. '
              'Everything else on wheels is exact cash: buses 5, 83, 54, 82 and 89, and the TK02 (its readers take no Mastercard). '
              'The fare boxes give no change, but the changer by the driver takes \u00a51,000 notes and coins, never \u00a55,000 or \u00a510,000 notes: carry about \u00a52,500 in small notes and coins on Wednesday and \u00a5280 \u00d72 for bus 5 on Thursday. '
              'Cash only, no card: Zakimi Soba (or PayPay), the Peace museum\u2019s exhibition room (\u00a5300), Tamaudun (\u00a5300), Shikinaen (\u00a5400), Fukushuen (\u00a5200), Hanahana Shoten and Potama. '
              'Keep \u00a51,700 on Sunday in case the museum refuses your card, and \u00a52,000 more on Wednesday if the Okinawa World ticket was not bought online. '
              'Break big notes by buying something small at a shop till: Don Quijote by the apartment is open until 5:00 on the night you arrive. '
              'Convenience-store tills do not change money as a rule, and bank counters keep weekday hours. If you withdraw cash at a 7-Eleven ATM, ask for \u00a59,000 rather than \u00a510,000: any amount under \u00a510,000 comes out in \u00a51,000 notes. '
              'On Wednesday evening add about ¥3,000 in cash for dinner at Umikaji Terrace, where cards vary by shop, ¥150 in coins for the TK02 and about ¥1,300 for the taxi up the hill. '
              'The Makishi lockers are cashless only.'),
    ('Getting around', 'Monorail inside Naha (airport to Makishi \u00a5320 and 16 min, Makishi to Shuri \u00a5290, Makishi to Asahibashi \u00a5250, Asahibashi to Akamine \u00a5290 and 7 min, Akamine to Makishi \u00a5290 and 12 min). Naha city buses are a flat \u00a5280. Yanbaru Express Bus \u00a51,900 to the aquarium. '
                       'TK02 Umikaji Liner: Akamine to Umikaji Terrace \u00a5150 each way. '
                       'Buses 83 or 54, 82 and 89 for the south; bus 29 for Yomitan and American Village. Outside central Naha you take a ticket when you board and pay the driver in cash when you get off; Naha city buses (numbers below 20) are paid in coins as you board. '
                       'Every bus step below names its destination sign: if your bus number does not turn up, any bus with that sign goes your way, and each ride card has a link that shows the day’s departures in Google Maps.'),
    ('Pace', 'Sunday, Tuesday and Thursday are full days with about 8 km of walking between stops each (an hour and three-quarters on foot, plus what you walk inside the sights); Wednesday has under 3 km, Monday about 4 km, mostly inside Ocean Expo Park. '
             'Five fixed points carry no slack: the museum on Sunday closes at 18:00, the 17:15 from 記念公園前 on Monday is the last express bus (after it the 17:22 bus 117, then only a taxi), the 13:38 bus from 座喜味入口 on Tuesday is the only afternoon bus, the 12:30 bus from 玉泉洞前 on Wednesday is the last one that keeps the day, and the 16:00 bus 89 from Itoman that evening is the one that reaches Umikaji Terrace before the 17:40 sunset. Everything else gives way if you run late.'),
    ('Sushi near the apartment (optional)', ' '.join('[%s](%s) (%s; on Google Maps: %s): %s ' % (ja, PLACES[key]['url'], en, PLACES[key]['g_h1'], txt) for key, ja, en, txt in SUSHI) + 'Not on a Wednesday: ちょこっと寿し 桜坂店 is closed on Wednesdays.'),
    ('Tax-free', 'Pay the tax-inclusive price, then get customs confirmation at departure before bag drop; the store refunds afterwards.'),
    ('Budget', 'Roughly \u00a542,000\u201350,000 per person for the six days excluding hotel and flights: about \u00a521,000\u201323,000 of fixed costs (express bus and aquarium, tickets, local buses, the taxi up to Umikaji Terrace and lockers), the rest food and souvenirs.'),
]
TRIP_START = '2026-12-12'                         # first day of the trip: the pages open on the current day while you travel
TRIP_LINE = 'Six days from an apartment on Kokusai-dori, travelling alone, on foot, by monorail and by local bus: a castle, a cave, the aquarium, a pottery village and a beach town. No car, no boat, nothing to drive.'
SOLO_LINE = 'Every price on this page is for one person. There is no single supplement anywhere, and the places you eat at are counters.'
days_js = []
for i, d in enumerate(DAYS):
    o = dict(date=d['date'], title=d['title'], v=d['v'], sum=d['sum'], steps=steps_js(d['steps']))
    if d.get('alt'):
        o['alt'] = d['alt']
    if d.get('planb'):
        o['planb'] = dict(title=d['planb']['title'], sum=d['planb']['sum'], steps=steps_js(d['planb']['steps']))
    days_js.append(o)

P_ = OUT + '/maps'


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
PH = {k: [dict(src=p['src'], page=p['page'], a=p['artist'], l=p['lic'], lu=p['licurl'], n=p.get('note', '')) for p in PHOTOS.get(k, [])] for k in used_places if PHOTOS.get(k)}


def photo_html(s, cls=''):
    """Figure for the first photo of the step's place, with the licence line."""
    ph = photos(s)
    if not ph:
        return ''
    p = ph[0]
    return '<figure class="photo %s"><img src="%s" alt="%s" loading="lazy"><figcaption>Photo: <a href="%s" target="_blank" rel="noopener">%s</a> · %s</figcaption></figure>' % (
        cls, p['src'], esc(s[4]), p['page'], esc(p['artist'] or 'Wikimedia Commons'), esc(p['lic']))


def split_line(name, pairs, joiner):
    """One JS statement per line, each under the chat's line limit: a long coordinate array is appended in chunks."""
    one = '%s=%s;' % (name, js(pairs))
    if len(one) < 1800:
        return [one]
    chunks, cur, n = [], [], 0
    for p in pairs:
        cur.append(p); n += len(js(p)) + 1
        if n > 1400:
            chunks.append(cur); cur, n = [], 0
    if cur:
        chunks.append(cur)
    return ['%s=%s;' % (name, js(chunks[0]))] + ['%s=%s.%s(%s);' % (name, name, joiner, js(c)) for c in chunks[1:]]


def step_line(name, stp):
    """A step with its ride cards; the rides go on a line of their own when the step would be too long."""
    full = '%s=%s;' % (name, js(stp))
    if len(full) < 1800:
        return [full]
    rides_, phr, tg = stp[12], stp[13], tour(stp)
    core = list(stp[:12]) + [None, None, None]
    one = '%s=%s;' % (name, js(core))
    tail = []
    if len(one) >= 1850 and stp[10]:                      # the longest steps: the tip goes onto a line of its own as well
        core[10] = None
        tail.append('%s[10]=%s;' % (name, js(stp[10])))
        one = '%s=%s;' % (name, js(core))
    out = [one] + tail
    if phr:
        out.append('%s[13]=%s;' % (name, js(phr)))
    for r in rides_ or []:
        out.append('%s[12]=%s[12]||[];' % (name, name))
        out[-1] = '%s[12]=(%s[12]||[]).concat(%s);' % (name, name, js(r))
    if tg:
        out.append('%s[14]=%s;' % (name, js(tg)))
    return out

# ------------------------------------------------------------------ built-in map page for the chat (raster levels)
lines = ['var V=' + js(VIEWS) + ';', 'var OX=' + str(OX) + ',OY=' + str(OY) + ',ST=' + str(int(STEP)) + ';', 'var L={};']
for k in sorted(R):
    pts = dp([tuple(p) for p in R[k]['coords']], 0.0011)
    out, px, py = [], 0, 0
    for lon, lat in pts:
        x, y = round((lon - OX) * STEP), round((lat - OY) * STEP)
        out.append([x - px, y - py])
        px, py = x, y
    lines += split_line("L[%s]" % js(k), out, 'concat')
lines.append('var D=[];')
for i, d in enumerate(DAYS):
    lines.append('D[%d]=%s;' % (i, js(dict(date=d['date'], title=d['title'], v=d['v'], sum=d['sum'], alt=d.get('alt', '')))))
    lines.append('D[%d].s=[];' % i)
    for j, stp in enumerate(d['steps']):
        lines += step_line('D[%d].s[%d]' % (i, j), steps_js([stp])[0])
    if d.get('planb'):
        pa, pb = plabels(d)
        lines.append('D[%d].b=%s;' % (i, js(dict(title=d['planb']['title'], sum=d['planb']['sum'], pa=pa, pb=pb))))
        lines.append('D[%d].b.s=[];' % i)
        for j, stp in enumerate(d['planb']['steps']):
            lines += step_line('D[%d].b.s[%d]' % (i, j), steps_js([stp])[0])
lines.append('var META={};')
for k, v in META.items():
    lines.append('META[%s]=%s;' % (js(k), js(v)))
lines.append('var PH={};')
for k, v in PH.items():                      # one photo per line: Commons file names can be very long
    lines.append('PH[%s]=[];' % js(k))
    for p in v:
        lines.append('PH[%s].push(%s);' % (js(k), js(p)))
data = '\n'.join(lines) + '\nvar MODE=' + js(MODE) + ',VL=' + js(VLABEL) + ';\nvar PAY=' + js(_D['PAY']) + ';'     # PAY: how the fare of each kind of ride is paid, keyed by a ride's pc
assert max(len(l) for l in lines) < 1900, max(len(l) for l in lines)

KXL = math.cos(math.radians(26.42))
# raster levels for the built-in map; only levels whose image files exist are listed
LEVELS = {
    'l0': dict(b=(127.10, 25.95, 128.51, 26.90), r=950), 'l1s': dict(b=(127.58, 26.05, 128.27, 26.50), r=2914), 'l1n': dict(b=(127.70, 26.35, 128.28, 26.74), r=2914),
    'l2': dict(b=(127.59, 26.14, 127.77, 26.261), r=8928), 'l2w': dict(b=(127.700, 26.280, 127.800, 26.440), r=8928),
    'l3': dict(b=(127.62, 26.165, 127.77, 26.2775), r=14000), 'l3w': dict(b=(127.738, 26.300, 127.773, 26.326), r=14000), 'l3y': dict(b=(127.733, 26.393, 127.763, 26.414), r=14000)}
LEVELS = {k: v for k, v in LEVELS.items() if all(os.path.exists('%s/zoom/%s-%s.png' % (MAPS, k, t)) for t in ('light', 'dark'))}
LV = {k: dict(b=list(v['b']), w=int(round((v['b'][2] - v['b'][0]) * KXL * v['r'])), h=int(round((v['b'][3] - v['b'][1]) * v['r']))) for k, v in LEVELS.items()}
imgs = ''.join('<img class="lv %s %s" data-l="%s" src="maps/zoom/%s-%s.png" alt="">\n' % ('lt' if t == 'light' else 'dk', v, v, v, t) for v in LEVELS for t in ('light', 'dark'))     # relative to the page, so that the map images load from a hosted copy too

# place labels drawn at run time: [min zoom, max zoom, lon, lat, text, class]; zoom is screen px per projected degree
LB = []


def lab(lo, hi, lon, lat, text, cls):
    LB.append([lo, hi, round(lon, 5), round(lat, 5), text, cls])


lab(0, 2600, 127.40, 26.60, 'East China Sea', 'bigsub'); lab(0, 2600, 128.33, 26.44, 'Pacific Ocean', 'bigsub')
lab(0, 4200, 128.018, 26.707, 'Kouri I.', 'sub'); lab(0, 4200, 127.807, 26.7135, 'Ie I.', 'sub')
lab(900, 4200, 128.013, 26.6638, 'Yagaji I.', 'sub'); lab(900, 4200, 127.2293, 26.5818, 'Aguni I.', 'sub'); lab(900, 4200, 127.1520, 26.3647, 'Tonaki I.', 'sub')
lab(900, 2600, 127.905, 26.665, 'Motobu Pen.', 'sub'); lab(0, 2900, 127.3073, 26.2345, 'Zamami I.', 'sub'); lab(0, 2900, 127.3565, 26.190, 'Tokashiki I.', 'sub')
BIG = ['那覇市', '名護市', '沖縄市', 'うるま市', '宜野湾市', '浦添市', '糸満市', '南城市', '豊見城市']
ROMAJI = {'那覇市': 'Naha', '宜野湾市': 'Ginowan', '石垣市': 'Ishigaki', '浦添市': 'Urasoe', '名護市': 'Nago', '糸満市': 'Itoman', '沖縄市': 'Okinawa City', '豊見城市': 'Tomigusuku',
          'うるま市': 'Uruma', '南城市': 'Nanjo', '国頭村': 'Kunigami', '大宜味村': 'Ogimi', '東村': 'Higashi', '今帰仁村': 'Nakijin', '本部町': 'Motobu', '恩納村': 'Onna', '宜野座村': 'Ginoza',
          '金武町': 'Kin', '伊江村': 'Ie', '読谷村': 'Yomitan', '嘉手納町': 'Kadena', '北谷町': 'Chatan', '北中城村': 'Kitanakagusuku', '中城村': 'Nakagusuku', '西原町': 'Nishihara',
          '与那原町': 'Yonabaru', '南風原町': 'Haebaru', '八重瀬町': 'Yaese', '粟国村': 'Aguni', '渡名喜村': 'Tonaki', '座間味村': 'Zamami', '渡嘉敷村': 'Tokashiki'}
nodes = [dict(place=r[0], name=r[1], lon=r[2], lat=r[3]) for r in J('labels.json')]      # [place, name, lon, lat]
nodes.sort(key=lambda e: BIG.index(e['name']) if e['name'] in BIG else 100)
for e in nodes:
    t = e
    name = ROMAJI.get(t['name'], t['name'])
    if t['name'] in BIG:
        lab(0, 4200, e['lon'], e['lat'], name, 'big')
    elif t['place'] == 'town':
        lab(650, 5200, e['lon'], e['lat'], name, 'big')
    else:
        lab(900, 5200, e['lon'], e['lat'], name, 'sub')
STN = {'那覇空港': 'Airport', '赤嶺': 'Akamine', '小禄': 'Oroku', '壺川': 'Tsubogawa', '旭橋': 'Asahibashi', '県庁前': 'Kenchō-mae', '美栄橋': 'Miebashi', '牧志': 'Makishi',
       '安里': 'Asato', 'おもろまち': 'Omoromachi', '古島': 'Furujima', '儀保': 'Gibo', '首里': 'Shuri'}
STN_EN = {'Airport': 'Airport', 'Akamine': 'Akamine', 'Oroku': 'Oroku', 'Tsubogawa': 'Tsubogawa', 'Asahibashi': 'Asahibashi', 'Prefectural Office': 'Kenchō-mae',
          'Miebashi': 'Miebashi', 'Makishi': 'Makishi', 'Asato': 'Asato', 'Omoromachi': 'Omoromachi', 'Furujima': 'Furujima', 'Gibo': 'Gibo', 'Shuri': 'Shuri',
          'Ishimine': 'Ishimine', 'Kyozuka': 'Kyōzuka', 'Urasoe-Maeda': 'Maeda', 'Tedako-Uranishi': 'Tedako-Uranishi'}
for e in J('mono.json')['elements']:
    en = e.get('tags', {}).get('name:en')
    if e['type'] == 'node' and en and STN_EN.get(en):
        lab(2300, 16000, e['lon'], e['lat'], STN_EN[en], 'st')
lab(2300, 16000, 127.6575, 26.1965, 'Naha Airport', 'st'); lab(2300, 16000, 127.6845, 26.2305, 'Naha Port', 'st'); lab(2300, 16000, 127.7195, 26.2135, 'Shuri', 'st')

legend_html = ''.join('<span><i style="--c:%s"></i>%s</span>' % (c, t) for m, t, c in LEGEND)
book_html = ''.join('<li><b>%s</b><span class="when">%s</span><span>%s</span></li>' % (b[0], b[1], rich(b[2])) for b in BOOK)
know_html = ''.join('<li><b>%s</b><span>%s</span></li>' % (k[0], rich(k[1])) for k in KNOW)

tpl_legend = ''.join('<span><i style="border-color:%s"></i>%s</span>' % ({'walk': 'var(--muted-foreground)', 'rail': 'var(--chart-2)', 'bus': 'var(--chart-4)', 'tour': 'var(--chart-4)'}[m], t) for m, t, c in LEGEND)
page = open(os.path.join(TRIP, 'page_tpl.html'), encoding='utf-8').read()
for k, v in {'__IMGS__': imgs, '__BOOK__': book_html, '__STAY__': STAY, '__KNOW__': know_html, '__DATA__': data, '__LEGEND__': tpl_legend,
             '__MAPDATA__': 'var LEVELS=' + js(LV) + ';\nvar LB=[\n' + ',\n'.join(js(x) for x in LB) + '\n];'}.items():
    assert k in page, k
    page = page.replace(k, v)
page = phr_fill(page)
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
    if tour(s):
        p['guide'] = dict(say=tour(s)['s'], look_for=['%s %s' % (b[0], b[1]) for b in TGM.points(tour(s))])
    p['directions_from_here'] = dir_url(s)
    if rides(s):
        p['bus'] = [dict(r, pay=pay_text(r), google_maps=bus_url(r, s)) for r in rides(s)]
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
KCOL = {'walk': 'ff707880', 'rail': 'ffd17f1d', 'bus': 'ff1b96e0', 'tour': 'ff0a76b9', 'start': 'ff1f241b'}   # aabbggrr
KICON = {'start': 'wht-circle', 'walk': 'grn-circle', 'rail': 'blu-circle', 'bus': 'ylw-circle', 'tour': 'org-circle'}


def length(pts):
    return sum(math.hypot((pts[i + 1][0] - pts[i][0]) * math.cos(math.radians(26.2)), pts[i + 1][1] - pts[i][1]) * 111.0 for i in range(len(pts) - 1))


def kml_line(name, mode, pts, desc):
    return '<Placemark><name>%s</name><styleUrl>#leg-%s</styleUrl><description>%s</description><LineString><tessellate>1</tessellate><coordinates>%s</coordinates></LineString></Placemark>' % (
        esc(name), mode, esc(desc), ' '.join('%.5f,%.5f,0' % (p[0], p[1]) for p in pts))


k = ['<?xml version="1.0" encoding="UTF-8"?>', '<kml xmlns="http://www.opengis.net/kml/2.2">', '<Document>',
     '<name>Okinawa without a car, 12-17 Dec 2026</name>',
     '<description><![CDATA[First-time visit, base at Condominio Makishi Annesso in Naha, no car, travelling alone. One folder per day; placemarks are numbered in visiting order. '
     'Lines are coloured by how you travel: grey on foot, blue monorail, amber bus. Bus lines follow roads and are approximate. Each bus stop says which bus to take, '
     'its destination sign and where to get off. Hours and prices checked in early December 2026.]]></description>']
for m in KCOL:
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
            bus = ''.join('<p><b>%s</b></p>' % esc(ride_text(r)) + (('<p><a href="%s">This leg in Google Maps: departures and alternatives</a></p>' % bus_url(r, s)) if bus_url(r, s) else '') for r in rides(s))
            links = '<p><a href="%s">Directions to this place from where you are (Google Maps)</a></p>' % dir_url(s)
            say = ''.join('<p>%s<br><i>%s</i><br>%s</p>' % (esc(p['ja']), esc(p['romaji']), esc(p['en'])) for p in PHB.expand(s[13] if len(s) > 13 else None)[:8])
            tg_ = ('<p><b>%s</b></p><ul>%s</ul>' % (esc(tour(s)['s']), ''.join('<li><b>%s</b> %s</li>' % (esc(b[0]), esc(b[1])) for b in TGM.points(tour(s))))) if tour(s) else ''
            body = '<![CDATA[<p><b>%s</b></p><p>%s</p>%s%s%s%s%s<p><i>Say or show:</i></p>%s]]>' % (esc(' · '.join([s[3] or ''] + meta)), esc(s[9]), tg_, bus, ('<p><i>Tip: %s</i></p>' % esc(s[10])) if s[10] else '', link, links, say)
            k.append('<Placemark><name>%d - %s - %s</name><styleUrl>#stop-%s</styleUrl><description>%s</description><Point><coordinates>%.5f,%.5f,0</coordinates></Point></Placemark>' % (
                j + 1, s[3], esc(full(s)), s[5], body, s[2], s[1]))
            if s[6] and s[6] in R:
                r = R[s[6]]
                frm = S[j - 1][4] if j else 'Apartment'
                desc = '%s, %s, %.1f km, about %s min' % (MODE[s[5]][0], s[4], r['dist_km'], r.get('min'))
                if r.get('segs'):
                    for g in r['segs']:
                        k.append(kml_line('%d. %s -> %s (%s)' % (j + 1, frm, s[4], MODE[g[0]][0]), g[0], r['coords'][g[1]:g[2]], '%s, %.1f km' % (MODE[g[0]][0], length(r['coords'][g[1]:g[2]]))))
                        nlines += 1
                else:
                    k.append(kml_line('%d. %s -> %s (%s)' % (j + 1, frm, s[4], MODE[s[5]][0]), s[5], r['coords'], desc))
                    nlines += 1
        if plan == 'b':
            k.append('</Folder>')
    k.append('</Folder>')
k.append('<Folder><name>Extra - sushi near the apartment (optional)</name>')
for _key, _ja, _en, _txt in SUSHI:
    _pl = PLACES[_key]
    k.append('<Placemark><name>%s - %s</name><styleUrl>#stop-walk</styleUrl><description><![CDATA[<p><b>%s</b></p><p>%s</p><p><a href="%s">%s on Google Maps</a></p>]]></description><Point><coordinates>%.5f,%.5f,0</coordinates></Point></Placemark>' % (
        esc(_ja), esc(_en), esc(_pl['g_h1']), esc(_txt), _pl['url'], esc(_pl['g_h1']), _pl['lon'], _pl['lat']))
k.append('</Folder>')
k += ['</Document>', '</kml>', '']
open(os.path.join(OUT, 'okinawa-itinerary.kml'), 'w', encoding='utf-8').write('\n'.join(k))

# ------------------------------------------------------------------ stand-alone live map page (MapLibre + OpenFreeMap tiles)
LJ = {}
for kk in sorted(R):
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
        pa, pb = plabels(d)
        o['b'] = dict(title=d['planb']['title'], sum=d['planb']['sum'], pa=pa, pb=pb, s=steps_js(d['planb']['steps']))
    live_days.append(o)
live_legend = ''.join('<span><i style="--c:var(--%s)"></i>%s</span>' % ({'walk': 'walk', 'rail': 'rail', 'bus': 'bus', 'tour': 'tour'}[m], t) for m, t, c in LEGEND)
live = open(os.path.join(TRIP, 'page_live.html'), encoding='utf-8').read()
live_vars = ['var HOME=' + js(ORIGIN) + ';', 'var MODE=' + js(MODE) + ';', 'var PAY=' + js(_D['PAY']) + ';', 'var D=' + js(live_days) + ';', 'var META=' + js(META) + ';', 'var PH=' + js(PH) + ';',
             'var VL=' + js(VLABEL) + ';', 'var T0=' + js(TRIP_START) + ';']
for key, val in {'__MAPDATA__': 'var V=' + js(VIEWS) + ';\nvar L=' + js(LJ) + ';', '__DATA__': '\n'.join(live_vars),
                 '__BOOK__': book_html, '__STAY__': STAY, '__KNOW__': know_html, '__LEGEND__': live_legend}.items():
    assert key in live, key
    live = live.replace(key, val)
live = phr_fill(live)
assert '__' + 'DATA' not in live
open(os.path.join(OUT, 'okinawa-itinerary-live.html'), 'w', encoding='utf-8').write(live)


# ------------------------------------------------------------------ place gallery (shown in the chat, also saved as a file)
def ride_html(s):
    """One line per bus ride: route number, destination sign, where to board and get off, fare, and how it is paid."""
    out = ''
    for r in rides(s):
        via = ('<i>%s</i>' % esc(r['via'])) if r.get('via') else ''
        pay = pay_text(r)
        u = bus_url(r, s)
        say = r.get('say') or ''
        bs, as_ = r.get('bsay') or '', r.get('asay') or ''
        out += ('<div class="ride"><span class="rno">%s%s</span><span class="rdest"><b>%s</b><span>%s</span>%s%s</span>'
                '<span class="rl"><b>%s</b> %s%s %s → <b>%s</b> %s%s %s · %s</span>%s%s</div>\n') % (
            esc(r['no']), ('<small>%s</small>' % esc(r['nsay'])) if r.get('nsay') else '', esc(r['dest']), esc(r['dest_en']), via,
            ('<i class="say">say: %s</i>' % esc(say)) if say else '', esc(r['board']), esc(r['board_en']), (' <i class="say">say: %s</i>' % esc(bs)) if bs else '', esc(r['dep']),
            esc(r['alight']), esc(r['alight_en']), (' <i class="say">say: %s</i>' % esc(as_)) if as_ else '', esc(r['arr']), esc(r['fare']),
            ('<span class="rp"><b>Pay:</b> %s</span>' % esc(pay)) if pay else '',
            ('<span class="rlk"><a class="lk" href="%s" target="_blank" rel="noopener">%s in Google Maps ↗</a></span>'
             % (esc(u), 'Train times' if r['no'] == 'ゆいレール' else 'Bus times')) if u else '')
    return ('<div class="rides">%s</div>' % out) if out else ''


def planbar(d, di):
    """The switch of a day that has two plans: one of them is shown at a time (the page script remembers which)."""
    pa, pb = plabels(d)
    return ('<div class="pbar" data-day="%d"><span>%s has two plans: pick one.</span><button type="button" data-p="a" aria-pressed="true">%s</button>'
            '<button type="button" data-p="b" aria-pressed="false">%s</button></div>\n') % (di, esc(d['date']), esc(pa), esc(pb))


def gallery(chat):
    """chat=True: photos by local path for the chat page; chat=False: the saved file (photos from Wikimedia Commons)."""
    tpl = phr_fill(open(os.path.join(TRIP, 'page_gallery.html'), encoding='utf-8').read()).replace('__PHRASEBOOK__', PHB.phrasebook_html())
    LOCAL = J('photo_local.json') if chat else {}
    if chat:
        for di_, d_, plan_, S_, j_, s_ in walk():
            for p_ in photos(s_):
                assert p_['src'] in LOCAL, 'no local copy of ' + p_['src'][:80] + ' (run local_photos.py)'
    gal, n_photos = [], 0
    phr_data = ['window.PHR=window.PHR||{};PHR.s=PHR.s||{};']

    def card(di, plan, d, S, j, s):
        nonlocal n_photos
        spec = s[13] if len(s) > 13 else None
        if spec:
            phr_data.append('PHR.s["d%d%s%d"]=%s;' % (di, plan, j, js(spec)))
        same = [x for x in S if s[11] and len(x) > 11 and x[11] == s[11]]            # the cards of this day that show the same place
        per = min(3, -(-len(photos(s)) // max(1, len(same))))                        # so that each of them shows its own photo
        k = same.index(s)
        ph = photos(s)[per * k:per * (k + 1)]
        cls = 'planb' if plan == 'b' else ''
        pics = ''
        for i, p in enumerate(ph[:3]):
            n_photos += 1
            src = LOCAL.get(p['src'], p['src']) if chat else p['src']
            big = src if chat else p['src'].replace('/960px-', '/1280px-')
            gal_entry = dict(f=big) if chat else dict(f=big, z=big)       # title, note and credit come from the card itself
            if i == 1 and p.get('note'):
                gal_entry['n'] = p['note']
            ix = next((q for q, x in enumerate(gal) if x == gal_entry), None)       # the same photo on several cards: one entry
            if ix is None:
                gal.append(gal_entry)
                ix = len(gal) - 1
            base = (i + 1, ix, i + 1, esc(full(s)))
            pics += (('<button class="p%d pic" data-i="%d" aria-label="Enlarge"><img alt=""></button>' % base[:2]) if chat else
                     ('<button type="button" class="p%d pic" data-i="%d" aria-label="Enlarge photo %d of %s"><img src="%s" alt="" loading="lazy"></button>' % (base + (src,))))
        if s[11] == 'condo':
            src = (OUT + '/maps/condo-map.png') if chat else 'maps/condo-map.png'      # the chat copy is drawn from this computer (absolute); the saved page travels (relative: GitHub Pages, 12 Dec 2026)
            ix = next((q for q, x in enumerate(gal) if x == dict(f=src)), None)
            if ix is None:
                gal.append(dict(f=src))
                ix = len(gal) - 1
            pics = (('<button class="p1 pic" data-i="%d" aria-label="Enlarge"><img alt=""></button>' % (ix,)) if chat else
                    ('<button type="button" class="p1 pic" data-i="%d" aria-label="Enlarge the map around the apartment"><img src="%s" alt="Map around the apartment" loading="lazy"></button>' % (ix, src)))
        if not pics:
            pics = '<div class="nop1"><span>%d<small>%s</small></span></div>' % (j + 1, MODE[s[5]][0])
        how = ' · '.join([x for x in [MODE[s[5]][0], s[7], s[8]] if x])
        title = ('<h3 class="nm"><a href="%s" target="_blank" rel="noopener">%s</a>%s</h3>' % (gmap(s), esc(full(s)), acts_html(s, chat))) if P(s) else ('<h3 class="nm"><span class="t">%s</span>%s</h3>' % (esc(s[4]), acts_html(s, chat)))
        credit = ''
        if ph:
            credit = ('<p class="pnote">%s</p>' % esc(ph[0]['note']) if ph[0].get('note') else '') + '<p class="credit">Photo%s: %s</p>' % ('s' if len(ph) > 1 else '', ' · '.join('<a href="%s" target="_blank">%s / %s</a>' % (p['page'], esc(p['artist']), esc(p['lic'])) for p in ph[:3]))
        if s[11] == 'condo':
            credit = '<p class="pnote">The apartment (marker 3) just south of Kokusai-dori, three minutes from Makishi station; Don Quijote is two blocks west, the Asato bus stop east.</p>'
        parts = ['<p class="txt">%s</p>' % esc(s[9])] + ([TGM.tour_html(tour(s), chat)] if tour(s) else []) + [ride_html(s)] + ([('<p class="tip">Tip: %s</p>' % esc(s[10]))] if s[10] else []) + [PHB.phr_html('d%d%s%d' % (di, plan, j), spec, shell=chat)] + [credit]
        multi = (' ' + ('three' if len(ph) > 2 else 'two')) if len(ph) > 1 and s[11] != 'condo' else ''
        return (('<article class="place %s"%s>\n  <div class="pics%s">%s</div>\n  <div class="body">\n    <p class="meta"><span class="n">%d</span><span class="tm">%s</span><span class="how">%s</span></p>\n'
                 '    %s\n    ') % (cls, '' if chat else ' data-day="%d"' % di, multi, pics, j + 1, esc(s[3]), esc(how), title)
                + (('\n' if chat else '\n    ').join(x for x in parts if x if x)) + '\n  </div>\n</article>\n')

    sections = []
    OMIT = {di for di, d in enumerate(DAYS, 1) if d.get('planb')} if (chat and CHAT_OMIT_PLAN_B) else set()   # the chat page leaves out the Plan B days to stay small; the saved file has them
    for di, d in enumerate(DAYS, 1):
        for plan, S in (('a', d['steps']), ('b', d.get('planb', {}).get('steps', []))):
            if not S or (plan == 'b' and di in OMIT):
                continue
            head = '<p class="dhead"><b>Day %d · %s</b>%s · %s</p>\n<p class="dsum">%s</p>\n' % (di, d['date'], '<em>Plan A</em>' if d.get('planb') else '', esc(d['title']), esc(d['sum']))
            if plan == 'a' and di in OMIT:
                head += '<p class="dsum omit">Plan B for this day is in the saved guide (okinawa-places.html) and on the live map.</p>\n'
            if plan == 'b':
                head = '<p class="dhead planb"><b>Day %d · %s</b> · %s</p>\n<p class="dsum">%s</p>\n' % (di, d['date'], esc(d['planb']['title']), esc(d['planb']['sum']))
            body = ''.join(card(di, plan, d, S, j, s) for j, s in enumerate(S))
            bar_ = planbar(d, di) if (plan == 'a' and d.get('planb')) else ''      # a day with two plans: the switch that shows one of them
            sections.append('%s<section class="day %s" data-day="%d" data-plan="%s">\n%s<div class="grid">\n%s</div>\n</section>\n' % (bar_, 'planb' if plan == 'b' else '', di, plan, head, body))
    book_g = '\n'.join('<li><b>%s</b> <span class="when">(%s)</span> %s</li>' % (esc(b[0]), esc(b[1]), rich(b[2])) for b in BOOK)
    know_g = '\n'.join('<li><b>%s.</b> %s</li>' % (esc(x[0]), rich(x[1])) for x in KNOW)
    gal_js = ['var GAL=[];'] + ['GAL[%d]=%s;' % (i, js(g)) for i, g in enumerate(gal)]
    phr_lines = ['<script>'] + phr_data + ['</script>']
    tabs = ''.join('<button type="button" data-f="%d">Day %d<small>%s</small></button>' % (i, i, d['date'].split(' ', 1)[1]) for i, d in enumerate(DAYS, 1))
    out = tpl
    for key, val in {'__CARDS__': ''.join(sections), '__BOOK__': book_g, '__KNOW__': know_g, '__STAY__': esc(STAY), '__CONDO__': esc(PLACES['condo']['url']),
                     '__GAL__': '\n'.join(gal_js), '__TABS__': tabs, '__LEGEND__': legend_html, '__TRIP__': esc(TRIP_LINE), '__SOLO__': esc(SOLO_LINE),
                     '__ICO_COPY__': ICO_COPY, '__ICO_NAV__': ICO_NAV}.items():
        assert key in out, key
        out = out.replace(key, val)
    if chat:                                       # the reference notes (solo, money, weather, closures) are in README.md: the chat page keeps the notes that were asked for
        short_ = '\n'.join('<li><b>%s.</b> %s</li>' % (esc(x[0]), rich(x[1])) for x in KNOW if x[0] in KNOW_CHAT)
        new_ = ('<details open><summary>Good to know: breakfast, taxis, tickets</summary>\n<ul>\n' + short_ + '\n</ul>\n'
                '<p class="know">Travelling alone, money, weather, closed days, getting around and the budget are in README.md and in the saved guide, okinawa-places.html.</p></details>')
        out = re.sub(r'<details><summary>Travelling alone, where you stay, and good to know</summary>.*?</details>', lambda m: new_, out, flags=re.S)
        assert 'Good to know: breakfast' in out
        # The chat page has a size limit, so it leaves out markup that every current browser supplies itself: a target="_blank" link
        # opens without an opener on its own (Safari 12.1 and later), and a button outside a form needs no type. The saved file keeps both.
        out = out.replace(' target="_blank" rel="noopener"', ' target="_blank"').replace('<button type="button" ', '<button ')
        # the names of the icon buttons and the day of each card are written back by the page script (the cards sit inside their day's section anyway)
        out = out.replace(' aria-label="Directions from where you are"', '').replace(' aria-label="Copy the name"', '').replace(' class="cp ib" aria-label="Copy the name"', ' class="cp ib"')
        for _n in range(1, 10):
            out = out.replace('<article class="place planb" data-day="%d">' % _n, '<article class="place planb">').replace('<article class="place " data-day="%d">' % _n, '<article class="place ">')
        _nocom = re.sub(r'/\*.*?\*/', '', out, flags=re.S)
        assert '/*' not in _nocom and '*/' not in _nocom, 'a comment-like sign outside a comment'   # only comments of the style sheet and the scripts hold this sign
        out = _nocom                                   # the reader does not need the comments of the code
    _long = max(out.split("\n"), key=len)
    assert len(_long) < 1950, (len(_long), _long[:160])
    out = out.replace('__PHR_DATA__', '\n'.join(phr_lines))
    return out, n_photos


gal, n_photos = gallery(False)
open(os.path.join(OUT, 'okinawa-places.html'), 'w', encoding='utf-8').write(gal)
chat, _n = gallery(True)
CHAT_DIR = '/private/var/folders/tw/y0t1g0ks5snfdktp2dt1fjzr0000gn/T/opencode/trip/chat'
os.makedirs(CHAT_DIR, exist_ok=True)
_omit = sum(len(photos(x)) for d_ in DAYS if d_.get('planb') for x in d_['planb']['steps']) if CHAT_OMIT_PLAN_B else 0
assert n_photos - _n == _omit, (_n, n_photos, _omit)     # a chat page that leaves out the Plan B days lacks exactly their photos
open(os.path.join(CHAT_DIR, 'okinawa-places.chat.html'), 'w', encoding='utf-8').write(chat)

# ------------------------------------------------------------------ Markdown
md = ['# Okinawa without a car, Sat 12 - Thu 17 Dec 2026', '',
      'Arrive Sat 12 Dec 19:20, depart Thu 17 Dec 20:15 (be at the airport by 17:45). Base: Condominio Makishi Annesso (コンドミニオ マキシ アネッソ), 3 min from Makishi station on Kokusai-dori. Travelling alone; monorail, local buses and one express bus; relaxed pace.', '',
      'Interactive versions: `okinawa-itinerary-live.html` (live map with every step, photo and Google Maps link), `okinawa-places.html` (the photo gallery of every place; tap a photo to enlarge it), `okinawa-itinerary.html` (same itinerary on a built-in map, works without internet), `okinawa-itinerary.kml` (import into Google My Maps to carry the trip in the Google Maps app).', '',
      'Every bus step names the bus, its destination sign (the Japanese name on the front, to look for or to type into Google Maps), where to board and get off, the fare and how it can be paid. '
       'Suica and PASMO work on the monorail and the Yanbaru Express Bus only; a contactless Mastercard also on buses 28 and 29; every other bus in this plan is paid in exact cash.', '',
      '## Book these now', ''] + ['- **%s** (%s). %s' % b for b in BOOK] + ['', '## Where you stay', '', STAY, '', '## Good to know', ''] + ['- **%s.** %s' % x for x in KNOW] + ['']
for di, d, plan, S, j, s in walk():
    if j == 0:
        md += ['## Day %d%s - %s - %s' % (di, ' Plan B' if plan == 'b' else '', d['date'], d['title'] if plan == 'a' else d['planb']['title']), '', (d['sum'] if plan == 'a' else d['planb']['sum']), '']
    name = '[%s](%s)' % (full(s), gmap(s)) if P(s) else s[4]
    md += ['%d. **%s - %s** (%s%s%s) · [directions from where you are](%s)' % (j + 1, s[3], name, MODE[s[5]][0], ', ' + s[7] if s[7] else '', ', ' + s[8] if s[8] else '', dir_url(s)), '   ' + s[9]]
    _tg = tour(s)
    if _tg:
        md += ['   *The guide: %s*' % _tg['s']] + ['   - **%s** %s' % (b[0], b[1]) for b in TGM.points(_tg)]
    md += ['   - %s → **%s** (%s)%s: %s (%s) %s → %s (%s) %s · %s · %s · %s' % (ride_label(r), r['dest'], (('say: ' + r['say'] + ', ') if r.get('say') else '') + r['dest_en'], (' · ' + r['via']) if r.get('via') else '',
                                                                          r['board'], r['board_en'] + ((', say: ' + r['bsay']) if r.get('bsay') else ''), r['dep'], r['alight'], r['alight_en'] + ((', say: ' + r['asay']) if r.get('asay') else ''), r['arr'], r['fare'], pay_text(r),
                                                                      ('[this leg in Google Maps](%s)' % bus_url(r, s)) if bus_url(r, s) else '') for r in rides(s)]
    md += (['   *Tip: ' + s[10] + '*'] if s[10] else [])
    _ph = PHB.expand(s[13] if len(s) > 13 else None)
    if _ph:
        md += ['   - To say or show: ' + ' · '.join('%s · *%s* · %s' % (p['ja'], p['romaji'], p['en']) for p in _ph[:8]) + (' · %d more in the phrasebook of the picture guide' % (len(_ph) - 8) if len(_ph) > 8 else '')]
    if plan == 'a' and j == len(S) - 1 and d.get('alt'):
        md += ['', 'Alternative: ' + d['alt']]
md += ['', '## Sources', '',
       'Map data (c) OpenStreetMap contributors (ODbL); walking routes: FOSSGIS foot router; road lines: OSRM; monorail alignment: OpenStreetMap. Photos: Wikimedia Commons, authors and licences credited per picture. '
       'Bus and train times from yui-rail.co.jp (times, fares, lockers), yanbaru-expressbus.com (timetable and fare tables valid from 1 Nov 2025) and kotsu-okinawa.org (weekday timetables: Ryukyu Bus 28/29/228 and 82/83, Naha Bus 5, Okinawa Bus 54, 89), '
       'tokyobus.jp (TK02 Umikaji Liner, timetable new from Aug 2026, read on the operator’s stop poster); aquarium and Ocean Expo Park: churaumi.okinawa and oki-park.jp (hours, dolphin show, the operator’s bus tables); Umikaji Terrace: umikajiterrace.com; Visit Japan Web: services.digital.go.jp; taxi fares: Okinawa General Bureau (notice of 10 Jul 2026, in force since 24 Aug 2026); tickets: the operators’ sites and Trip.com (reports H to M); Zakimi Castle: vill.yomitan.okinawa.jp and yomitan-kankou.jp; '
       'American Village illumination: chatan.jp (Chatan Town Tourism Association); other opening hours and prices checked on official sites in early December 2026. '
       'Apartment facts from the property listings (check-in 15:00, check-out 10:00).', '']
open(os.path.join(OUT, 'okinawa-itinerary.md'), 'w', encoding='utf-8').write('\n'.join(md))

# the day-by-day reminders (THINGS-TO-REMEMBER.md) are written from the same plan
runpy.run_path(os.path.join(TRIP, 'reminders.py'), run_name='__reminders__')

# every inline script of the three pages must parse (a broken template would otherwise only fail silently in the browser)
import subprocess, tempfile
for name, html_ in (('itinerary', page), ('live', live), ('places', gal), ('chat', chat)):
    for i, block in enumerate(re.findall(r'<script>(.*?)</script>', html_, flags=re.S)):
        with tempfile.NamedTemporaryFile('w', suffix='.js', delete=False, encoding='utf-8') as fh:
            fh.write(block)
        r = subprocess.run(['node', '--check', fh.name], capture_output=True, text=True)
        os.unlink(fh.name)
        assert r.returncode == 0, (name, i, r.stderr[:300])
print('scripts parse |', end=' ')
print('chat page chars', len(page), '| data lines', len(lines), 'max line', max(len(l) for l in lines), '| features', len(feats))
print('live page chars', len(live), '| gallery chars', len(gal), 'chat gallery chars', len(chat), 'photos', n_photos, '| kml lines', nlines, '| md chars', len('\n'.join(md)), '| levels', sorted(LEVELS))
