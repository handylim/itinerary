#!/usr/bin/env python3
"""Ryukyu Bus fare table for route 82 (玉泉洞糸満線, 改定 2024/04/01), read from the operator's PDF by OCR with bounding boxes.
Source: https://daiichibus.co.jp/ryukyubus/wp-content/uploads/2024/03/82%E7%95%AA%E6%9C%AC%E7%B7%9A-1.pdf (saved as 82fare.pdf)
Page 0 = 下り 玉泉洞向け, page 1 = 上り 糸満向け.  Layout: rows = alighting stops (with their 整理券 zone), cells = fare from
the boarding zone, one cell per zone from x0 with a fixed pitch.   python3 parse82.py [show]  ->  fares82.json"""
import json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); RES = os.path.dirname(HERE); OCR = os.path.join(RES, 'ocr')
PDF, URL, W = os.path.join(HERE, '82fare.pdf'), 'https://daiichibus.co.jp/ryukyubus/wp-content/uploads/2024/03/82%E7%95%AA%E6%9C%AC%E7%B7%9A-1.pdf', 3200
out = {}
for pg, key in ((1, 'up'), (0, 'down')):
    png, txt = os.path.join(HERE, 'p%d.png' % pg), os.path.join(HERE, 'p%d.ocr.txt' % pg)
    if not os.path.exists(txt):
        if not os.path.exists(png):
            subprocess.run([os.path.join(OCR, 'pdf2png'), PDF, str(pg), str(W), png], check=True, capture_output=True)
        with open(txt, 'w') as f:
            subprocess.run([os.path.join(OCR, 'ocr'), png], check=True, stdout=f)
    T = []
    for line in open(txt, encoding='utf-8'):
        p = line.split(' ', 4)
        if len(p) == 5:
            T.append((int(p[0]) + int(p[3]) // 2, int(p[1]), int(p[2]), p[4].strip()))
    stops = {}
    for Y, X, w, t in T:                                     # stop labels: "<row no.><name>" at the left
        m = re.match(r'(\d{1,2})\s*(\D.*)', t)
        if m and X < 160 and 190 <= Y <= 2160:
            stops[m.group(2).replace(' ', '')] = dict(no=int(m.group(1)), y=Y, zone=None, fares=[])
    for name, s in stops.items():                            # the row: its 整理券 zone, then one fare cell per lower zone
        row = sorted((X, w, t) for Y, X, w, t in T if abs(Y - s['y']) < 20 and X > 780)
        zs = [(X, t) for X, w, t in row if re.fullmatch(r'\d{1,2}', t) and X < 880]
        if not zs:                                           # the first stop prints no number: it is zone 1
            s['zone'] = 1 if s['no'] == 0 else None
            continue
        s['zone'] = int(zs[0][1])
        cells = [(X, w, t) for X, w, t in row if re.fullmatch(r'\d{3}( \d{3})*', t)]
        if not cells:
            continue
        x0 = cells[0][0]
        for X, w, t in cells:                                 # a token may hold several cells ("190 190")
            parts = t.split()
            for i, v in enumerate(parts):
                s['fares'].append(int(v))
    out[key] = dict(url=URL, title='玉泉洞糸満線 ' + ('上り 糸満向け' if key == 'up' else '下り 玉泉洞向け'), revised='2024/04/01', stops=stops)
json.dump(out, open(os.path.join(HERE, 'fares82.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)


def fare(direction, board, alight):
    t = out[direction]
    if board not in t['stops'] or alight not in t['stops']:
        return None, None
    z = t['stops'][board]['zone']
    if z is None:
        return None, 'zone of %s not read' % board
    f = t['stops'][alight]['fares'][z - 1] if t['stops'][alight]['fares'] and z >= 1 and z <= len(t['stops'][alight]['fares']) else None
    return f, '%s: %s (zone %d) -> %s (zone %d)' % (t['title'], board, z, alight, t['stops'][alight]['zone'])


if __name__ == '__main__':
    print('82', fare('up', '玉泉洞前', '平和祈念堂入口'), fare('up', '平和祈念堂入口', 'ひめゆりの塔前'), fare('up', 'ひめゆりの塔前', '糸満バスターミナル'))
    if len(sys.argv) > 1:
        for k, t in out.items():
            for n, s in t['stops'].items():
                if n in ('玉泉洞前', '平和祈念堂入口', 'ひめゆりの塔前', '糸満バスターミナル'):
                    print('  ', k, n, s['zone'], s['fares'])
