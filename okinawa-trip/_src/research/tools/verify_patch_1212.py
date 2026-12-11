# -*- coding: utf-8 -*-
# 12 Dec 2026: checks for what was added that day (kept for the record)
import ast
p='verify.py'; t=open(p,encoding='utf-8').read()
NEW = r'''CHAT_LIMIT = 198000          # the chat takes a page of at most 200,000 characters, passed whole; the rest is room to spare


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


'''
a="def run(verbose=True):"
assert t.count(a)==1; t=t.replace(a,NEW+a)
b="    tour_checks()\n"
assert t.count(b)==1; t=t.replace(b,b+"    notes_checks()\n")
c="  * the guide's notes                            every stop has notes or is listed as without;"
assert t.count(c)==1
t=t.replace(c,"  * ride signs and Japanese names (12 Dec)   every destination sign has its spelling in Latin letters (sayit.py); every Japanese\n                                                 name in brackets in the guide's notes is spelled as a research report spells it;\n                                                 a day with two plans shows one at a time; the chat page stays under its limit\n"+c)
ast.parse(t); open(p,'w',encoding='utf-8').write(t); print('verify.py: 5 checks of 12 Dec added')
