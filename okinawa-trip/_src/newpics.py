#!/usr/bin/env python3
"""Extra Commons photos for new stops.  search "term" ...  |  add <key> "File:A.jpg" ...  |  info "File:A.jpg" """
import json, os, re, subprocess, sys, time, urllib.parse
SRC = os.path.dirname(os.path.abspath(__file__)); UA = 'OkinawaItineraryBuilder/1.0 (personal trip planning)'; W = 1100
def curl(url):
    for attempt in range(4):
        r = subprocess.run(['curl', '-s', '-m', '40', '-A', UA, '-w', '\n%{http_code}', url], capture_output=True, text=True).stdout
        body, _, code = r.rpartition('\n')
        if code.strip() == '200' and body.strip().startswith('{'): return body
        time.sleep(3 + attempt * 4)
    print('  http fail', code.strip()[:40]); return ''
def clean(s): return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', s or '')).strip()
def info(p):
    ii = p['imageinfo'][0]; em = ii.get('extmetadata', {})
    return dict(title=p['title'], w=ii['width'], h=ii['height'], page=ii['descriptionurl'],
                src=(ii.get('thumburl') or '').split('?')[0].replace('/%dpx-' % W, '/960px-'),
                small=(ii.get('thumburl') or '').split('?')[0].replace('/%dpx-' % W, '/420px-'),
                artist=clean(em.get('Artist', {}).get('value', ''))[:80], lic=em.get('LicenseShortName', {}).get('value', ''),
                licurl=em.get('LicenseUrl', {}).get('value', ''), desc=clean(em.get('ImageDescription', {}).get('value', ''))[:200],
                date=em.get('DateTimeOriginal', {}).get('value', '')[:10])
def search(term, n=8):
    u = 'https://commons.wikimedia.org/w/api.php?action=query&generator=search&gsrnamespace=6&gsrlimit=%d&prop=imageinfo&iiprop=url%%7Csize%%7Cextmetadata&iiurlwidth=%d&format=json&gsrsearch=%s' % (n, W, urllib.parse.quote('filetype:bitmap ' + term))
    try: d = json.loads(curl(u))
    except Exception as e: print('  commons fail', term, str(e)[:60]); return []
    out = []
    for p in (d.get('query', {}).get('pages', {}) or {}).values():
        if not p['title'].lower().endswith(('.jpg', '.jpeg')): continue
        c = info(p); c['rank'] = p.get('index', 99); c['q'] = term
        if c['w'] >= 900 and c['w'] >= c['h'] * 0.5: out.append(c)
    time.sleep(1.0); return sorted(out, key=lambda c: c['rank'])
if __name__ == '__main__':
    a = sys.argv[1:]
    if a[0] == 'search':
        res = {}
        for t in a[1:]:
            cs = search(t); print('== %s (%d)' % (t, len(cs)))
            for c in cs: print('   %-4s %5dx%-5d %-12s %s | %s' % (c['lic'], c['w'], c['h'], c['date'][:10], c['title'][5:95], c['desc'][:70]))
            for c in cs: res.setdefault(c['title'], c)
        fn = os.path.join(SRC, 'pics_new_candidates.json')
        old = json.load(open(fn, encoding='utf-8')) if os.path.exists(fn) else {}
        old.update(res); res = old            # keep earlier searches
        json.dump(res, open(fn, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    elif a[0] == 'add':
        key, files = a[1], a[2:]
        PH = json.load(open(os.path.join(SRC, 'photos.json'), encoding='utf-8'))
        for f in files:
            u = 'https://commons.wikimedia.org/w/api.php?action=query&titles=%s&prop=imageinfo&iiprop=url%%7Csize%%7Cextmetadata&iiurlwidth=%d&format=json' % (urllib.parse.quote(f), W)
            for p in json.loads(curl(u)).get('query', {}).get('pages', {}).values():
                if 'imageinfo' not in p: print('missing', f); continue
                c = info(p)
                e = {k: c[k] for k in ('src', 'page', 'artist', 'lic', 'licurl', 'date')}; e['title'] = c['title'][5:]
                PH.setdefault(key, [])
                if not any(x['page'] == e['page'] for x in PH[key]): PH[key].append(e); print('added', key, e['title'])
        json.dump(PH, open(os.path.join(SRC, 'photos.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
