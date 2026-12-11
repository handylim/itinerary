#!/usr/bin/env python3
"""Local 800 px copies of every photo the itinerary uses (for the chat page, which cannot fetch them itself).
Run after changing photos or the itinerary:  python3 local_photos.py   -> photos/*.jpg and photo_local.json"""
import json, os, runpy, subprocess, tempfile, urllib.parse

SRC = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(SRC)
PH = json.load(open(os.path.join(SRC, 'photos.json'), encoding='utf-8'))
D = runpy.run_path(os.path.join(SRC, 'days_data.py'))
used = sorted({s[11] for d in D['DAYS'] for s in d['steps'] + d.get('planb', {}).get('steps', []) if len(s) > 11 and s[11]})
L = {}
UA = 'OkinawaItineraryBuilder/1.0 (personal trip planning)'
for k in used:
    for i, p in enumerate(PH.get(k, [])):
        fn = os.path.join(OUT, 'photos', '%s-%d.jpg' % (k, i + 1))
        if not os.path.exists(fn):
            tmp = os.path.join(tempfile.gettempdir(), 'okinawa_photo_thumb.jpg')
            subprocess.run(['curl', '-s', '-m', '90', '-A', UA, '-o', tmp, p['src']], check=True)
            subprocess.run(['sips', '-Z', '800', '-s', 'format', 'jpeg', '-s', 'formatOptions', '82', tmp, '--out', fn], capture_output=True, check=True)
            os.remove(tmp)
            print('added', os.path.basename(fn))
        L[p['src']] = fn
for f in os.listdir(os.path.join(OUT, 'photos')):
    if f.endswith('.jpg') and os.path.join(OUT, 'photos', f) not in L.values():
        os.remove(os.path.join(OUT, 'photos', f))
        print('removed unused', f)
json.dump(L, open(os.path.join(SRC, 'photo_local.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(L), 'local photos for', len(used), 'places')
