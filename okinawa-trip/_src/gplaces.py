#!/usr/bin/env python3
"""Google Maps place data for new stops:  python3 gplaces.py show   |   python3 gplaces.py save   (list in Q)"""
import json, os, subprocess, sys, tempfile, urllib.parse
SRC = os.path.dirname(os.path.abspath(__file__))
Q = [  # key, search query, English name, Japanese name
 ('blueseal_kokusai', 'ブルーシール 国際通り店 那覇', 'Blue Seal Ice Cream, Kokusai-dori', 'ブルーシール 国際通り店'),
 ('amdepot', 'アメリカンデポ 北谷', 'American Depot', 'アメリカンデポ'),
 ('depot_seaside', 'クリスマスランド デポアイランドシーサイドビル 北谷', 'Depot Island Seaside Building (Christmas Land, Angel Wings)', 'デポアイランドシーサイドビル'),
 ('hans', 'ジャンボステーキハンズ 美浜店', "JUMBO STEAK HAN'S, Mihama", "ジャンボステーキハンズ 美浜店"),
 ('aw_mihama', 'A&W 美浜店 北谷町', 'A&W Mihama', 'A&W 美浜店'),
 ('warayui', 'わらゆい 国際通り 那覇', 'Warayui Kokusai-dori (Okinawan cuisine with live folk songs)', 'わらゆい 国際通り'),
 ('depot_boardwalk', 'デポアイランド ボードウォーク 北谷', 'Depot Island Boardwalk', 'デポアイランドボードウォーク'),
]
EX = open(os.path.join(SRC, 'gextract3.js'), encoding='utf-8').read()


def run(url):
    sp = os.path.join(tempfile.gettempdir(), 'gplace_script.json')
    json.dump([{'nav': url, 'after': 11000, 'eval': EX}], open(sp, 'w'))
    r = subprocess.run(['node', os.path.join(SRC, 'cdp2.js'), 'about:blank', sp], capture_output=True, text=True)
    for line in r.stdout.split('\n'):
        if line.startswith('NAVEVAL'):
            i = line.find('{')
            try: return json.loads(line[i:].strip())
            except Exception as e: print('  parse fail', line[:200])
    if r.stderr.strip(): print('  node stderr', r.stderr[-300:])
    return None


if __name__ == '__main__':
    P = json.load(open(os.path.join(SRC, 'places.json'), encoding='utf-8'))
    save = len(sys.argv) > 1 and sys.argv[1] == 'save'
    for key, q, en, ja in Q:
        d = run('https://www.google.com/maps/search/?api=1&query=' + urllib.parse.quote(q) + '&hl=ja')
        if not d: print('!!', key, 'no result'); continue
        if d.get('consent'): print('!!', key, 'consent page'); continue
        if d.get('first') and d['h1'] in ('Results', '結果', ''):
            d = run(d['first'] + '?hl=ja') or d
        print('==', key, '| h1:', d['h1'], '| jp:', d['jp'], '| addr:', d['addr'][:70], '| site:', d['site'][:50], '| rating:', d['rating'], '| ll:', d['lat'], d['lon'])
        print('   hours:', d['hours'][:170], '| phone:', d['phone'], '| url:', d['url'][:120])
        if save and d['h1'] not in ('Results', '結果', ''):
            P[key] = dict(en=en, ja=ja, g_h1=d['h1'], g_jp=d['jp'], addr=d['addr'], site=d['site'], rating=d['rating'], hours=d['hours'][:90], lat=round(d['lat'], 7), lon=round(d['lon'], 7), url=d['url'], hours_full=d['hours'], phone=d['phone'])
    if save:
        json.dump(P, open(os.path.join(SRC, 'places.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0); print('saved places.json')
