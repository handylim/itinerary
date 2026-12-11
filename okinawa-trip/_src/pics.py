#!/usr/bin/env python3
"""Find freely licensed photos (Wikimedia Commons) for every place of the itinerary.
Writes pics_candidates.json: place id -> list of candidates (thumb url, file page, author, licence, size)."""
import json, os, re, subprocess, sys, time, urllib.parse

TRIP = os.path.dirname(os.path.abspath(__file__))
UA = 'OkinawaItineraryBuilder/1.0 (personal trip planning)'
W = 1100   # display width of the thumbnails we link to

# id -> (search terms on Commons, [Wikipedia titles as lang:Title])
P = {
 'airport': (['Naha Airport monorail station', '那覇空港駅 ゆいレール'], ['en:Naha Airport']),
 'monorail': (['Yui Rail train Naha', 'ゆいレール 列車'], ['en:Okinawa Urban Monorail']),
 'market': (['Makishi Public Market', '牧志公設市場'], ['ja:牧志公設市場', 'en:Makishi Public Market']),
 'kokusai': (['Kokusai-dori Naha', '国際通り 那覇'], ['en:Kokusai-dori', 'ja:国際通り']),
 'sakaemachi': (['Sakaemachi Arcade Naha', '栄町商店街 那覇', '泉崎・栄町商店街'], ['ja:泉崎・栄町商店街']),
 'donQuijote': (['Don Quijote Kokusai-dori', 'ドン・キホーテ 国際通り店', 'Don Quijote Naha Kokusai'], []),
 'heiwa': (['Heiwa-dori Naha shopping street', '平和通り商店街 那覇'], ['ja:平和通り (那覇市)']),
 'shuri_castle': (['Shuri Castle Seiden 2026', 'Shuri Castle 首里城 正殿 2026', '首里城 正殿'], ['en:Shuri Castle', 'ja:首里城']),
 'kinjo': (['Kinjo stone road Shuri', '金城町石畳道'], ['ja:金城町石畳道', 'en:Kinjō Stone Road']),
 'tamaudun': (['Tamaudun'], ['en:Tamaudun', 'ja:玉陵']),
 'museum': (['Okinawa Prefectural Museum', '沖縄県立博物館・美術館'], ['en:Okinawa Prefectural Museum', 'ja:沖縄県立博物館・美術館']),
 'soba': (['Okinawa soba bowl', '沖縄そば'], ['en:Okinawa soba', 'ja:沖縄そば']),
 'churaumi': (['Okinawa Churaumi Aquarium Kuroshio Sea tank', '沖縄美ら海水族館 黒潮の海', 'Okinawa Churaumi Aquarium exterior'], ['en:Okinawa Churaumi Aquarium', 'ja:沖縄美ら海水族館']),
 'okichan': (['Okichan Theater dolphin', 'おきちゃん劇場 イルカ', 'Okichan Theatre'], ['ja:おきちゃん劇場']),
 'turtle': (['Sea turtle pool Ocean Expo Park', 'ウミガメ飼育場 海洋博公園', 'Ocean Expo Park sea turtle'], []),
 'bise': (['Bise Fukugi tree road', '備瀬のフクギ並木'], ['ja:備瀬のフクギ並木', 'en:Bise no Fukugi Namiki']),
 'emerald': (['Emerald Beach Ocean Expo Park Okinawa', 'エメラルドビーチ 海洋博公園'], ['ja:エメラルドビーチ (沖縄県)']),
 'kouri_bridge': (['Kouri Bridge', '古宇利大橋'], ['en:Kouri Bridge', 'ja:古宇利大橋']),
 'kouri_tower': (['Kouri Ocean Tower', '古宇利オーシャンタワー'], ['ja:古宇利オーシャンタワー']),
 'manzamo': (['Manzamo', '万座毛'], ['en:Manzamo', 'ja:万座毛']),
 'amvillage': (['American Village Chatan', 'アメリカンビレッジ'], ['en:American Village (Okinawa)', 'ja:アメリカンビレッジ']),
 'depot': (['Depot Island Chatan', 'デポアイランド'], ['ja:デポアイランド']),
 'okinawa_world': (['Gyokusendo cave', '玉泉洞', 'Okinawa World Gyokusendo'], ['en:Gyokusendo', 'ja:沖縄ワールド']),
 'peace_park': (['Okinawa Peace Memorial Park Itoman', '沖縄平和祈念公園 平和の礎'], ['en:Okinawa Prefectural Peace Memorial Museum', 'ja:沖縄平和祈念公園']),
 'himeyuri': (['Himeyuri Peace Museum', 'ひめゆり平和祈念資料館', 'Himeyuri no To'], ['en:Himeyuri Peace Museum', 'ja:ひめゆり平和祈念資料館']),
 'tomarin': (['Tomari Port Naha', '泊港 那覇', 'Tomarin Naha'], ['ja:泊港']),
 'zamami': (['Zamami Island', '座間味島'], ['en:Zamami, Okinawa', 'ja:座間味島']),
 'takatsuki': (['Takatsukiyama Zamami', '高月山 座間味', 'Zamami observation deck'], ['ja:座間味島']),
 'furuzamami': (['Furuzamami Beach', '古座間味ビーチ'], ['ja:古座間味ビーチ', 'en:Furuzamami Beach']),
 'tsuboya': (['Tsuboya pottery street Naha', '壺屋やちむん通り', 'Tsuboya Okinawa pottery'], ['ja:壺屋やちむん通り', 'en:Tsuboya, Okinawa']),
 'umikaji': (['Umikaji Terrace Senagajima', '瀬長島ウミカジテラス'], ['ja:瀬長島ウミカジテラス']),
 'ashibinaa': (['Ashibinaa outlet', '沖縄アウトレットモールあしびなー'], ['ja:沖縄アウトレットモールあしびなー']),
 'ryutan': (['Ryutan Naha pond', '龍潭 那覇'], ['ja:龍潭 (那覇市)']),
 'shikinaen': (['Shikinaen'], ['en:Shikinaen', 'ja:識名園']),
 'naminoue': (['Naminoue Shrine', '波上宮'], ['en:Naminoue Shrine', 'ja:波上宮']),
 'naminoue_beach': (['Naminoue Beach', '波の上ビーチ'], ['ja:波の上ビーチ']),
 'fukushuen': (['Fukushuen garden Naha', '福州園'], ['en:Fukushūen', 'ja:福州園']),
 'taco_rice': (['Taco rice', 'タコライス'], ['en:Taco rice', 'ja:タコライス']),
 'umibudo': (['Sea grapes Okinawa umibudo', '海ぶどう'], ['ja:クビレズタ']),
 'senbero': (['Sakaemachi Arcade bar Naha izakaya'], []),
}


def curl(url):
    for attempt in range(4):
        r = subprocess.run(['curl', '-s', '-m', '40', '-A', UA, '-w', '\n%{http_code}', url], capture_output=True, text=True).stdout
        body, _, code = r.rpartition('\n')
        if code.strip() == '200' and body.strip().startswith('{'):
            return body
        time.sleep(3 + attempt * 4)
    print('  http fail', code.strip(), url[:90])
    return ''


def clean(s):
    s = re.sub(r'<[^>]+>', '', s or '')
    return re.sub(r'\s+', ' ', s).strip()


def info(p):
    ii = p['imageinfo'][0]
    em = ii.get('extmetadata', {})
    return dict(title=p['title'], w=ii['width'], h=ii['height'], page=ii['descriptionurl'],
                thumb=(ii.get('thumburl') or '').split('?')[0], small=(ii.get('thumburl') or '').split('?')[0].replace('/%dpx-' % W, '/360px-'),
                artist=clean(em.get('Artist', {}).get('value', ''))[:80], lic=em.get('LicenseShortName', {}).get('value', ''),
                licurl=em.get('LicenseUrl', {}).get('value', ''), desc=clean(em.get('ImageDescription', {}).get('value', ''))[:160],
                date=em.get('DateTimeOriginal', {}).get('value', '')[:10])


def commons_search(term, n=8):
    u = 'https://commons.wikimedia.org/w/api.php?action=query&generator=search&gsrnamespace=6&gsrlimit=%d&prop=imageinfo&iiprop=url%%7Csize%%7Cextmetadata&iiurlwidth=%d&format=json&gsrsearch=%s' % (n, W, urllib.parse.quote('filetype:bitmap ' + term))
    try:
        d = json.loads(curl(u))
    except Exception as e:
        print('  commons fail', term, str(e)[:60]); return []
    out = []
    for p in (d.get('query', {}).get('pages', {}) or {}).values():
        t = p['title'].lower()
        if not t.endswith('.jpg') and not t.endswith('.jpeg'):
            continue
        c = info(p)
        if c['w'] >= 900 and c['w'] >= c['h'] * 0.5:
            c['rank'] = p.get('index', 99); c['q'] = term
            out.append(c)
    time.sleep(1.0)
    return out


def wiki_lead(lang, title):
    u = 'https://%s.wikipedia.org/w/api.php?action=query&titles=%s&prop=pageimages&piprop=original%%7Cname&redirects=1&format=json' % (lang, urllib.parse.quote(title))
    try:
        d = json.loads(curl(u))
    except Exception as e:
        return None
    pages = (d.get('query', {}).get('pages', {}) or {})
    for p in pages.values():
        name = p.get('pageimage')
        if not name or not name.lower().endswith(('.jpg', '.jpeg')):
            return None
        time.sleep(1.0)
        u2 = 'https://commons.wikimedia.org/w/api.php?action=query&titles=File:%s&prop=imageinfo&iiprop=url%%7Csize%%7Cextmetadata&iiurlwidth=%d&format=json' % (urllib.parse.quote(name), W)
        try:
            d2 = json.loads(curl(u2))
        except Exception:
            return None
        for p2 in (d2.get('query', {}).get('pages', {}) or {}).values():
            if 'imageinfo' in p2:
                c = info(p2); c['rank'] = 0; c['q'] = '%s:%s lead' % (lang, title)
                return c
    return None


res = {}
for pid, (terms, wikis) in P.items():
    cands = []
    for lang_t in wikis:
        lang, title = lang_t.split(':', 1)
        c = wiki_lead(lang, title)
        if c:
            cands.append(c); break
    seen = {c['title'] for c in cands}
    for t in terms:
        for c in commons_search(t):
            if c['title'] not in seen:
                cands.append(c); seen.add(c['title'])
    res[pid] = cands
    print('%-14s %2d candidates: %s' % (pid, len(cands), ' | '.join((c['title'][5:60]) for c in cands[:4])))
json.dump(res, open(os.path.join(TRIP, 'pics_candidates.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print('saved')
