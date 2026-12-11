#!/usr/bin/env python3
"""Okinawa Bus zone fare tables for route 29 (also valid for 28 between 美浜 and Naha: same stops, jointly run).
Source: okinawabus.com PDFs, text read with PDFKit.  python3 parse.py [show]  ->  fares.json
Each PDF holds four tables (下り/上り × 牧志経由/久茂地経由).  A row reads: <stop> <its zone> <fare from zone 1> <fare from zone 2> ..."""
import json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); RES = os.path.dirname(HERE)
FILES = {'29_down.pdf': 'https://okinawabus.com/wp/wp-content/uploads/2016/03/6c23613e4023516aa99e93b89362114e.pdf',
         '29_up.pdf': 'https://okinawabus.com/wp/wp-content/uploads/2016/03/291.pdf'}
TABLES = {}       # table code -> (direction, variant)
for pdf, url in FILES.items():
    txt = os.path.join(HERE, pdf[:-4] + '.txt')
    if not os.path.exists(txt):
        s = subprocess.run(['osascript', '-l', 'JavaScript', os.path.join(RES, 'tk02', 'pdf2txt.js'), os.path.join(HERE, pdf)], capture_output=True, text=True).stdout
        open(txt, 'w', encoding='utf-8').write(s)
    code, title = '', ''
    for line in open(txt, encoding='utf-8').read().split('\n'):
        p = line.strip().split()
        if re.fullmatch(r'\d{6}', p[0] if p else ''):
            code = p[0]; title = ''; continue
        if p[:2] == ['停留所名', '整理券']:
            continue
        if len(p) >= 2 and re.fullmatch(r'\d+', p[1] if len(p) > 1 else '') is None and ('読谷向け' in line or '那覇向け' in line):
            title = line.strip()
            d = 'down' if '下り' in line else 'up'; v = 'makishi' if '牧志経由' in line else 'kumoji'
            TABLES[code] = dict(id='%s_%s' % (d, v), direction=d, variant=v, title=title, url=url, pdf=pdf, stops={})
            continue
        if len(p) >= 2 and re.fullmatch(r'\d+', p[1]) and all(re.fullmatch(r'\d+', x) for x in p[2:]) and TABLES:
            t = TABLES[code]['stops']
            if p[0] not in t or len(p) - 2 > len(t[p[0]]['fares']):
                t[p[0]] = dict(zone=int(p[1]), fares=[int(x) for x in p[2:]])
out = {t['id']: dict((k, v) for k, v in t.items() if k != 'id') for t in TABLES.values()}
json.dump(out, open(os.path.join(HERE, 'fares.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)


def fare(direction, board, alight):
    """fare for board -> alight in the table of that direction (both variants tried)"""
    for v in ('makishi', 'kumoji'):
        t = out.get('%s_%s' % (direction, v))
        if t and board in t['stops'] and alight in t['stops']:
            b, a = t['stops'][board], t['stops'][alight]
            if b['zone'] < a['zone'] and len(a['fares']) >= b['zone']:
                return a['fares'][b['zone'] - 1], '%s, zone %d -> zone %d' % (t['title'], b['zone'], a['zone'])
    return None, None


if __name__ == '__main__':
    print('tables:', sorted(out))
    for d, b, a in (('down', '牧志', '座喜味'), ('down', '那覇バスターミナル', '座喜味入口'), ('up', '座喜味入口', '美浜アメリカンビレッジ入口'),
                    ('up', '座喜味', '美浜アメリカンビレッジ入口'), ('up', '美浜アメリカンビレッジ入口', '那覇バスターミナル'), ('up', '美浜アメリカンビレッジ入口', '県庁北口'),
                    ('down', '那覇バスターミナル', '美浜アメリカンビレッジ入口')):
        f, how = fare(d, b, a)
        print('  %-4s %s -> %s : %s   (%s)' % (d, b, a, f, how))
