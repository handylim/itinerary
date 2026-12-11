#!/usr/bin/env python3
"""One-off: places, photos and local 800 px copies for the west-coast day (Day 5). Run once from any directory."""
import json, os, subprocess, urllib.parse
SRC = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # _src
OUT = os.path.dirname(SRC)
def J(n): return json.load(open(os.path.join(SRC, n), encoding='utf-8'))
def W(n, o): open(os.path.join(SRC, n), 'w', encoding='utf-8').write(json.dumps(o, ensure_ascii=False, indent=1) + '\n')
P, PH, L = J('places.json'), J('photos.json'), J('photo_local.json')
import runpy
D = runpy.run_path(os.path.join(SRC, 'days_data.py'))
def bs(en, ja, q, c): return dict(en=en, ja=ja, g_h1='', g_jp='', addr='', site='', rating='', hours='', lat=c[0], lon=c[1],
                                  url='https://www.google.com/maps/search/?api=1&query=' + urllib.parse.quote(q), hours_full='')
def pl(en, ja, h1, jp, addr, site, rating, c, slug, fid):
    return dict(en=en, ja=ja, g_h1=h1, g_jp=jp, addr=addr, site=site, rating=rating, hours='', lat=c[0], lon=c[1],
                url='https://www.google.com/maps/place/%s/data=!4m2!3m1!1s%s' % (slug, fid), hours_full='')
P['makishi_bs'] = bs('Makishi bus stop (牧志)', '牧志バス停', '牧志 バス停 那覇', D['MAKISHI_BS'])
P['zakimi_bs'] = bs('Zakimi bus stop', '座喜味バス停', '座喜味バス停 読谷村', D['ZAKIMI_BS'])
P['mihama_bs'] = bs('Mihama American Village Entrance bus stop', '美浜アメリカンビレッジ入口バス停', '美浜アメリカンビレッジ入口バス停 北谷町', D['MIHAMA_BS'])
P['akamine_sta'] = bs('Akamine Station', '赤嶺駅', '赤嶺駅 那覇', D['AKAMINE_STA'])
P['kokusai_iriguchi_bs'] = bs('Kokusai-dori Entrance bus stop', '国際通り入口バス停', '国際通り入口バス停 那覇', D['KOKUSAI_IRIGUCHI_BS'])
P['zakimi'] = pl('Zakimi Castle', '座喜味城跡', 'Zakimi Castle Ruins', '座喜味城跡', 'Zakimi 708-6, Yomitan, Nakagami District, Okinawa 904-0301, Japan',
                 'https://bunka.nii.ac.jp/heritages/detail/173575', '4.3', D['ZAKIMI_CASTLE'], 'zakimi-castle-ruins', '0x34e51120929aa65f:0xa6e58af9110a7808')
P['yachimun'] = pl('Yachimun no Sato', 'やちむんの里', 'Yachimun no Sato', 'やちむんの里', '2653-1 Zakimi, Yomitan, Nakagami District, Okinawa 904-0301, Japan',
                   'https://www.yomitan-kankou.jp/tourist/watch/1611319504/', '4.2', D['YACHIMUN'], 'yachimun-no-sato', '0x34e5113d9c9fee93:0x75a11f61f4cb1ea')
P['zakimi_soba'] = pl('Zakimi Soba', '座喜味そば', 'Zakimi Soba', '座喜味そば', '2958-8 Zakimi, Yomitan, Nakagami District, Okinawa 904-0301, Japan',
                      'https://zakimisoba.com/', '4.7', D['ZAKIMI_SOBA'], 'zakimi-soba', '0x34e511004d9e55af:0x94e3aa6bc429aeda')
P['sunset_beach'] = pl('Sunset Beach', '北谷公園サンセットビーチ', 'Chatan Park Sunset Beach', '北谷公園サンセットビーチ', '2 Mihama, Chatan, Nakagami District, Okinawa 904-0115, Japan',
                       '', '4.4', D['SUNSET_BEACH'], 'chatan-park-sunset-beach', '0x34e5130fd0b247c1:0x29d955628f6887b0')
W('places.json', P)
# photos: candidates saved by research/photos_day5_candidates.json (Wikimedia Commons API, 960 px thumbs)
C = {c['title']: c for c in J('research/photos_day5_candidates.json')}
def ph(title, note=''):
    c = C['File:' + title]
    r = dict(src=c['src'], page=c['page'], artist=c['artist'], lic=c['lic'], licurl=c['licurl'], date=c['date'], title=title)
    if note: r['note'] = note
    return r
PH['zakimi'] = [ph('座喜味城趾アーチ門 - panoramio.jpg', 'The second-enclosure arch gate: most of its stones are original.'),
                ph('Zakimi Burg, äußerer Ring.jpg', 'The curved outer walls, with the East China Sea beyond.')]
PH['sunset_beach'] = [ph('Chatan Sunset Beach 20150317.JPG'), ph('Chatan Sunset Beach (west) 20150317-2.JPG', 'Looking west, toward the sunset.')]
for p in PH['amvillage']:
    if 'Palm_tree' in p['src']:
        p['note'] = 'The big palm-tree sign in front of Depot Island. The Ferris wheel behind it was dismantled in 2022; an 18-storey hotel stands there now.'
W('photos.json', PH)
# local 800 px copies for the chat page
CAND = os.path.join(SRC, 'research', 'cand')
files = {'zakimi-1': 'c01.jpg', 'zakimi-2': 'c00.jpg', 'sunset_beach-1': 'c05.jpg', 'sunset_beach-2': 'c07.jpg'}
srcs = {'zakimi-1': PH['zakimi'][0]['src'], 'zakimi-2': PH['zakimi'][1]['src'], 'sunset_beach-1': PH['sunset_beach'][0]['src'], 'sunset_beach-2': PH['sunset_beach'][1]['src']}
for name, c in files.items():
    dst = os.path.join(OUT, 'photos', name + '.jpg')
    subprocess.run(['sips', '-Z', '800', '-s', 'format', 'jpeg', '-s', 'formatOptions', '82', os.path.join(CAND, c), '--out', dst], capture_output=True)
    L[srcs[name]] = dst
    print(name, os.path.getsize(dst))
W('photo_local.json', L)
print('places', len(P), 'photo sets', len(PH), 'local', len(L))
