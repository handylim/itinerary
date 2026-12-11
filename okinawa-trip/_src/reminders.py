#!/usr/bin/env python3
"""Writes ../THINGS-TO-REMEMBER.md: what to remember on each day of the trip, as short tables and lists.
The wording is written here; the order of the stops is checked against the plan (days_data.py), so the file cannot drift from the
guide pages. Run by itinerary.py after every build, or on its own:  python3 _src/reminders.py"""
import json, os, runpy
import importlib.util

SRC = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(SRC)
DAYS = runpy.run_path(os.path.join(SRC, 'days_data.py'))['DAYS']
PLACES = json.load(open(os.path.join(SRC, 'places.json'), encoding='utf-8'))
_ts = importlib.util.spec_from_file_location('tourguide', os.path.join(SRC, 'tourguide.py'))       # the guide's notes, the same as on the pages
TGM = importlib.util.module_from_spec(_ts)
_ts.loader.exec_module(TGM)


def guide_block(day_no, plan='a', head="What to look for: your guide's notes"):
    """The guide's notes of a day, in the order of the stops: the name of the place, what the guide says, then what to look for."""
    out = []
    for j, s in enumerate(steps(day_no, plan)):
        t = TGM.TOUR.get('d%d%s%d' % (day_no, plan, j))
        if not t:
            continue
        out += ['**%s**' % t['n'], '', t['s'], ''] + ['- **%s** %s' % (b[0], b[1]) for b in TGM.points(t, True)] + ['']      # the points of the chat page; the saved pages add a few
    return (['', '**%s**' % head, '', 'Every fact here has a checked source (VERIFICATION.md); the cards of the guide pages and okinawa-itinerary.md carry a point or two more at some places.', ''] + out) if out else []


def steps(day, plan='a'):
    d = DAYS[day - 1]
    return d['steps'] if plan == 'a' else d['planb']['steps']


def sushi_lines():
    """The two sushi places asked for on 12 Dec 2026 (report N7), for the box of Saturday: the evening of the arrival."""
    a, b = PLACES['sushi_otokomae'], PLACES['sushi_uozushi']
    return ['築地男前鮓（つきじ おとこまえずし）, [on Google Maps](%s): on Google it is listed as %s. 国際通り屋台村, stall 2 (牧志3-11-17), 2 minutes from the apartment: a counter of 8 seats, sets of 5 or 8 pieces with Okinawan fish. Saturday and Sunday 12:00–15:00 and 17:00–24:00 (last order 23:30); Monday to Friday 17:00–24:00. Cards (Mastercard); no bookings, so go early; phone 070-5690-9333. The hours and prices of its listing (5 pieces ¥2,200, 8 pieces ¥3,800) are about two years old, so allow a little more.' % (a['url'], a['g_h1']),
            'Full, or shut? 魚寿司 公設市場総本店（うおずし）, [on Google Maps](%s): 松尾2-11-11, beside Makishi Public Market, 7 minutes away under the arcades. Counter seats, a single guest is welcome; the speciality is Okinawan-farmed bluefin tuna. Friday and Saturday 16:00–24:00 (last order 23:00); Monday to Thursday and Sunday 16:00–23:00 (last order 22:30); no fixed closing day. Cards (Mastercard); dinner ¥2,000–5,000; phone 098-860-9651.' % b['url'],
            'Not on a Wednesday: ちょこっと寿し 桜坂店 is closed on Wednesdays.',
            'To say: お酒は飲みません (osake wa nomimasen: I don\'t drink alcohol) and ソフトドリンクをください (sofuto dorinku o kudasai: a soft drink, please); both are in the phrasebook.']

def table(head, rows):
    cell = lambda x: str(x).replace('|', '/').replace('\n', ' ')
    out = ['| ' + ' | '.join(cell(h) for h in head) + ' |', '|' + ' --- |' * len(head)]
    out += ['| ' + ' | '.join(cell(c) for c in r) + ' |' for r in rows]
    return '\n'.join(out)


def day(day_no, title, weather, forget, rows, ifs, plan='a', extra=()):
    """rows: (time, what to do, have ready, step index or None, a word of that step's title).
    The day ends with the guide's notes of its stops (tourguide.py); extra adds lines after them."""
    S = steps(day_no, plan)
    for r in rows:
        if r[3] is not None:
            assert r[4].lower() in S[r[3]][4].lower(), (day_no, plan, r[3], r[4], S[r[3]][4])      # the row points at the stop it names
    L = ['', '## %s — %s' % (DAYS[day_no - 1]['date'], title), '',
         '*Weather: %s*' % weather.replace('**', ''), '', '**Do not forget**', ''] + ['- ' + x for x in forget] + ['', '**Timeline**', '',
         table(['Time', 'What to do', 'Have ready'], [r[:3] for r in rows])]
    for head, items in ifs:
        L += ['', '**%s**' % head, ''] + ['- ' + x for x in items]
    L += guide_block(day_no, plan) + list(extra)
    return '\n'.join(L)


CARD_CASH = table(['Where', 'How to pay'], [
    ['Monorail', 'Tap your contactless Mastercard at the gate. The sign toward Shuri is てだこ浦西 (Tedako-Uranishi; a few trains end at 首里 Shuri: they do as far as there), toward the airport 那覇空港 (Naha Airport)'],
    ['Yanbaru Express Bus (Monday)', '¥1,900 to the driver as you board: cash, or a contactless credit card. Keep the cash.'],
    ['Buses 29 and 28 (Tuesday)', 'Tap your Mastercard when you board and again when you get off, on buses with the touch sticker; otherwise exact cash'],
    ['TK02 Umikaji Liner (Wednesday)', 'Exact cash only: no Mastercard, no IC card'],
    ['Buses 83, 54, 82, 89 (Wednesday), bus 5 (Thursday)', 'Cash only. Bus 5 is paid in coins as you board.'],
    ['Hanahana Shoten, Potama, Zakimi Soba, Tamaudun, Peace museum, Shikinaen, Fukushuen', 'Cash only'],
    ['Makishi station lockers', 'Card or IC card only: they take no cash'],
])

MD = []
MD += ['# Okinawa, 12–17 Dec 2026: what to remember, day by day', '',
       'Read your day\'s box with breakfast. The times are the same as in the guide pages (rebuilt on 12 Dec 2026). '
       'At the end of each day come your guide\'s notes for its stops: what a guide would tell you there, and what to look for. '
       'The weather is the forecast of Thu 11 Dec 2026, 17:00 (Japan Meteorological Agency), read again on Sat 12 Dec: nothing in it moves a day. Check it once more on the evening of the 12th for Sunday and Monday, and on Tue 15 Dec for the flight.', '',
       '## The week at a glance', '',
       table(['Day', 'Weather (forecast of 11 Dec)', 'The one thing that cannot slip'], [
           ['Sat 12 Dec', 'Cloudy, rain late in the evening (50 %) · 21–24 °C', 'The check-in desk at the main building closes at 23:00'],
           ['Sun 13 Dec', '**Rain likely** (80 %) · 22–26 °C', 'Castle slot at 12:00 · museum closes 18:00, last entry 17:30'],
           ['Mon 14 Dec', '**Rain at times** (80 %) · 20–25 °C', 'The last bus back leaves at 17:15'],
           ['Tue 15 Dec', 'Dry, cloudy (30 %) · 20–24 °C', 'Bus 29 at 07:48 and at 13:38: each is the only one'],
           ['Wed 16 Dec', 'Dry, clouds and sun (30 %) · 20–25 °C', 'Bus 82 at 12:30, then the 16:00 bus 89: they keep the sunset'],
           ['Thu 17 Dec', 'Dry, cloudy (40 %, less certain) · 20–26 °C', 'Monorail at about 17:00 for the 20:15 flight'],
       ]), '',
       'It will be warmer than a usual December (21 and 17 °C): take a compact umbrella, shoes that grip and a light layer for air-conditioned buses. No heavy-rain or typhoon outlook was in force for 13–16 Dec on the 11th.',
       'Two wishes of yours are fixed in the plan: American Village on Tuesday (the only plan of that day now), and the sunset at Umikaji Terrace on Wednesday, the driest day of the week.', '']

MD += ['## Every day', '', '**The apartment**', '',
       '- Condominio Makishi Annesso（コンドミニオ マキシ アネッソ）, 2-7-2-2 Makishi, Naha. Three minutes from Makishi station, on Kokusai-dori.',
       '- There is no front desk: check in and check out at the main building, コンドミニオマキシ, three minutes away. Check-out is by 10:00.',
       '- For a taxi driver, show this line (it is also the first phrase of the Taxi group in the phrasebook):', '',
       '> 那覇市牧志2丁目7-2-2 コンドミニオ マキシ アネッソ（牧志駅の近く）', '',
       '**Card and cash**', '', CARD_CASH, '',
       '- On the local buses (28, 29, 83, 54, 82, 89) and the TK02: get on by the middle door, take a numbered ticket and pay the driver when you get off.',
       '- No change is given. The changer by the driver takes ¥1,000 notes and ¥500, ¥100 and ¥50 coins, never ¥5,000 or ¥10,000 notes.',
       '- If your bus does not come: any bus with the same destination sign goes your way. The sign is on every ride card, and "Bus times in Google Maps" on the card shows the next departures.', '',
       '**Phone and safety**', '',
       '- 110 is the police, 119 an ambulance or a fire, from any phone.',
       '- To find a place: tap the copy icon by its name in the guide and paste it into Google Maps. The arrow next to it opens the route from where you are.',
       '- Keep the battery charged: the QR codes, tickets and this plan live on the phone.', '']

MD.append(day(1, 'Arrival', 'cloudy, rain late in the evening',
              ['Visit Japan Web QR code and passport at immigration (the paper forms still work if the code fails).',
               'The check-in desk closes at 23:00; the last monorail leaves the airport at 23:30.',
               'Break a ¥10,000 note at Don Quijote on Kokusai-dori (open until 5:00): the buses on Wednesday and Thursday need ¥1,000 notes and coins.'],
              [('19:20', 'Land. Immigration and baggage take 45–60 minutes', 'QR code, passport', 0, 'airport'),
               ('about 20:30', 'Monorail to Makishi, 16 minutes. Follow the ゆいレール signs through the 2F walkway to the domestic terminal (15 minutes on foot)', 'Mastercard · ¥320', 1, 'monorail'),
               ('about 20:50', 'Check in at the main building コンドミニオマキシ, then the apartment', 'Booking name', 2, 'apartment'),
               ('21:15', 'Late supper at Steak House 88, 11 minutes west along Kokusai-dori', 'Last order 22:30', 3, 'steak'),
               ('about 22:15', 'Blue Seal ice cream on the way back (optional)', 'Closes about 22:30', 4, 'ice cream')],
              [('If it is raining (rain is expected late this evening)',
                ['Eat at Taira Seimenjo next to the apartment (soba until 22:00) or take bentos from Don Quijote. Skip the ice cream.']),
               ('Rather sushi than steak tonight (asked for on 12 Dec)', sushi_lines()),
               ('If the flight is late',
                ['A taxi to the apartment costs about ¥1,950–2,550 and takes 15–25 minutes (about 20 % more after 22:00). Show the driver the address line above.'])]))

MD.append(day(2, 'Shuri Castle and Naha', '**rain likely**',
              ['Your castle ticket is for the 12:00 slot. Be at the Seiden entrance a little before. Shoes come off inside: have a bag for them.',
               'The museum is closed on Monday, so today is your only chance. Last entry 17:30.',
                'The air show at the air base (美ら島エアフェスタ2026) puts the monorail on a special timetable today: your times are approximate, and trains toward the airport are full before it and after 15:00. You ride the other way.',
               'Tamaudun (¥300) takes cash only.'],
              [('09:00', 'Monorail to Shuri (11 minutes), then 10 minutes on foot up through the Kankaimon gate', '¥290', 0, 'shuri'),
               ('10:15', 'Kinjo stone road down to Tamaudun and back up', '¥300 in cash', 1, 'tamaudun'),
               ('12:00', 'Inside the rebuilt main hall, with your timed ticket', 'Webket QR code', 2, 'seiden'),
               ('13:25', 'Monorail back to Makishi, then 11 minutes on foot to the soba shop', '¥290', 3, 'eibun'),
               ('13:45', 'Lunch at OKINAWA SOBA EIBUN: write your name on the list at the door', 'About ¥1,000–1,500', 3, 'eibun'),
               ('14:45', 'Kokusai-dori, the "Miracle Mile" (no pedestrian zone on 13 Dec: called off for rain)', '', 4, 'miracle mile'),
               ('15:30', 'Prefectural Museum: special exhibition first, then the permanent galleries', '¥1,700 day pass · keep the cash as a back-up', 5, 'museum'),
               ('18:10', 'Monorail Omoromachi to Makishi (2 stops), then 4 minutes on foot', '¥250', 6, 'market'),
               ('18:15', 'Dinner upstairs at Makishi Public Market: choose fish downstairs, have it cooked on the 2nd floor', 'Last orders 20:00', 6, 'market')],
              [('If it is raining (likely today)',
                ['Keep the two indoor hours: the main hall at 12:00 and the museum from 15:30.',
                 'The coral flagstones of the stone road are slippery when wet: walk slowly, and give Tamaudun ten minutes or skip it.',
                 'The Sunday pedestrian zone on Kokusai-dori is called off for 13 Dec. Walk the covered market streets just south of it, 平和通り and 市場本通り (about 7 minutes from Makishi station, with a continuous roof), and go to the museum at 15:00 instead of 15:30.',
                 'The market and its upstairs kitchens are indoors.']),
               ('If EIBUN is closed (it closes some days; look at its Instagram on Saturday)',
                ['金月そば 那覇店, four minutes north of Makishi station.'])]))

MD.append(day(3, 'The aquarium by express bus', '**rain at times**',
              ['The bus leaves at 08:40 sharp from Kenchō-kitaguchi, in front of Palette Kumoji, on the Palette Kumoji side of the road. Be there by 08:30.',
               'The last bus back is the 17:15. After it come only the 17:22 bus 117 and, last of all, a taxi of about ¥27,000.',
               'Seats only: if the bus is full, the next one is at 10:20.',
               'The whale sharks are fed at 15:00: see the 13:00 dolphin show, not the 15:00 one.'],
              [('06:45', 'Breakfast at Hanahana Shoten: buy a ticket at the machine, 朝そば定食', 'About ¥880, cash', 0, 'breakfast'),
               ('08:15', 'Leave the apartment: 15 minutes on foot west along Kokusai-dori (or monorail 2 stops to Kenchō-mae)', '', 1, 'yanbaru'),
               ('08:40 → 10:45', 'Yanbaru Express Bus to 記念公園前. There is a 10-minute toilet stop on the way', '¥1,900 to the driver', 1, 'yanbaru'),
               ('11:00', 'Aquarium: lunch first (Inoh restaurant on the 4th floor, or the café by the tank), then the small tanks, the coral reef and a first look at the big tank', 'Ticket QR code, or ¥2,180 by card', 2, 'aquarium'),
               ('12:50', 'Dolphin show at 13:00 at the Okichan Theater, then the sea turtles and the manatee next door', 'Free', 3, 'dolphin'),
               ('13:45', 'Back inside with the same ticket. At the Kuroshio Sea tank by 14:40 for the 15:00 feeding', 'Same ticket', 4, 'kuroshio'),
               ('15:45', 'Bise fukugi tree road (dry weather only)', 'Free', 5, 'bise'),
               ('16:40', 'At the bus stop: the one on the park side of the road, under the overpass', '', 6, 'return bus'),
               ('17:15 → 19:12', 'Bus to Furujima (古島駅前), then the monorail to Makishi', '¥1,900 + ¥250', 6, 'return bus'),
               ('19:35', 'Dinner at わらゆい 国際通り: be seated for the 20:00 show', 'About ¥2,000–3,000', 7, 'dinner')],
              [('If it is raining (likely today)',
                ['Everything you came for is under a roof: the aquarium, the dolphin theatre and the turtle pools. Skip the Bise lane and stay inside until 16:40.',
                 'Get off one stop later, at ロイヤルビューホテル美ら海（水族館）, and go in through the North Gate: the shortest way in the rain.']),
               ('Tired, or hungry early',
                ['The 16:15 bus reaches Furujima at 18:12 and you are home by about 18:50. Leave out the lane then.']),
               ('Missed the 17:15, or it was full',
                ['The 117番 for 那覇空港 leaves the same stop at 17:22 and reaches 旭橋・那覇バスターミナル at 19:25: ¥2,770, then the monorail (¥250). Home about 19:45.',
                 'After that only a taxi is left, about ¥26,800–28,500 for two and a quarter hours: ask the staff at the central gate to call a Nago or Motobu firm, or use DiDi or Uber.'])]))

MD.append(day(4, 'Zakimi Castle and American Village', 'dry, cloudy: a good day for this',
              ['American Village is the one plan today. The 07:48 bus is the only morning bus through Zakimi, and the 13:38 from 座喜味入口 the only afternoon one; American Village itself cannot be missed (see below).',
               'Sunset is at 17:40; the winter lights come on at 17:00.',
               'Leave Depot Island by 19:20 for the 19:38 bus home.'],
              [('07:05', 'Breakfast at Hanahana Shoten (or Potama, pork-tamago onigiri from 7:00)', 'Cash', 0, 'breakfast'),
               ('07:35', 'At the 牧志 stop on Kokusai-dori, a minute from your door', '', 1, 'makishi stop'),
               ('07:48 → 09:12', 'Bus 29 to 座喜味', '¥1,180: tap your card twice, or exact cash (notes go in through the driver\'s separate slot)', 2, 'zakimi bus stop'),
               ('09:30', 'Zakimi Castle. There are no rails on the wall tops', 'Free', 3, 'zakimi castle'),
               ('11:00', 'Lunch at Zakimi Soba at its opening', 'About ¥1,000: cash or PayPay', 4, 'zakimi soba'),
               ('12:20', 'Walk 30 minutes to Yachimun no Sato. Leave the village by 13:15', '', 5, 'yachimun'),
               ('13:38 → 14:07', 'Bus 29 from 座喜味入口 to 美浜アメリカンビレッジ入口', '¥590', 6, 'bus 29'),
               ('14:15–17:50', 'American Depot, Depot Island, the Seaside building, Sunset Beach from 16:40', '', 7, 'american depot'),
               ('18:00', 'Dinner at JUMBO STEAK HAN\'S on Depot Island', '¥1,500–3,300', 11, 'boardwalk'),
               ('19:38 → 20:30', 'Bus 28 to the Naha Bus Terminal, then the monorail to Makishi. Home about 20:50', '¥840 + ¥250', 12, 'bus 28')],
              [('If you miss the 07:48',
                ['Take the 08:45 bus 28 from the Naha Bus Terminal (monorail to Asahibashi), get off at 読谷診療所前 at 10:07 and take the Yomitan village bus (東西ルート, ¥200) at 10:23: pottery village 11:08, castle gate 11:12.',
                  'Or leave the castle out: bus 28 runs from the Naha Bus Terminal to 美浜アメリカンビレッジ入口 about every 20–40 minutes (08:45, 09:00, 09:20, 10:00, 10:20, 11:15, 11:35, 12:40, 13:00, 13:20, 13:50, 14:35, 15:30, 16:00, 17:05), about half an hour each, ¥840.']),
               ('No second plan today',
                ['You asked for American Village for sure, so the earlier alternative (the outlet mall and the Umikaji Terrace) is dropped; the Umikaji sunset is on Wednesday now.']),
               ('Sushi after American Village',
                ['築地男前鮓, 2 minutes from the apartment, takes orders until 23:30 on weekdays, and 魚寿司 by the market until 22:30. Details on Saturday.'])]))

MD.append(day(5, 'The cave, the memorials and the Umikaji sunset', 'dry, clouds and sun: the best day of the week',
              ['Every bus today takes cash only: have about ¥2,500 in ¥1,000 notes and coins.',
               'The 12:30 bus from 玉泉洞前 is the last one that keeps the day (the next is 13:50).',
               'Do not take the 16:55 bus 89 from Itoman: it detours and takes until 18:00. The 16:00 is the one that gets you to the sunset.',
                'Order the taxi at Akamine on DiDi or Uber as the monorail leaves Asahibashi (about 16:56), and carry about ¥3,000 in cash: cards vary by shop on the terrace.'],
              [('07:20', 'Breakfast: pork-tamago onigiri at Potama. Hanahana Shoten is closed on Wednesdays', '¥450 each, cash', 0, 'breakfast'),
               ('08:05', 'Monorail Makishi to Asahibashi (5 minutes), then 4 minutes on foot to the Naha Bus Terminal', '¥250', 1, 'terminal'),
               ('08:30 → 09:30', 'Bus 83 (or the 08:45 bus 54) to 玉泉洞前', '¥670, cash', 2, 'okinawa world'),
               ('09:30', 'Okinawa World: the cave, the Eisa show at 10:30, buffet lunch from 11:00', 'Web ticket ¥1,800 (or ¥2,000 at the gate) · buffet ¥1,980', 2, 'okinawa world'),
               ('12:30 → 12:51', 'Bus 82 to 平和祈念堂入口', '¥490, cash', 3, 'peace'),
               ('13:00', 'Peace Memorial Park and its museum', '¥300, cash', 3, 'peace'),
               ('14:11 → 14:19', 'Bus 82 to ひめゆりの塔前', '¥340, cash', 4, 'himeyuri'),
               ('14:20', 'Himeyuri Peace Museum (closes 17:25, last entry 17:00)', '¥450, card or cash', 4, 'himeyuri'),
               ('15:34 → 15:52', 'Bus 82 to 糸満バスターミナル', '¥320, cash', 5, 'back to naha'),
               ('16:00 → 16:46', 'Bus 89 to the Naha Bus Terminal', '¥670, cash', 5, 'back to naha'),
               ('16:52', 'Four minutes on foot to Asahibashi station, then the monorail to Akamine (four stops, 7 minutes, about 16:56 → 17:03)', '¥290', 6, 'akamine'),
               ('17:05', 'Taxi from Akamine station up to Umikaji Terrace: 3.7 km, about 10 minutes. By bus instead: TK02 at 17:30, on the terrace 17:43', 'about ¥1,300, cash · TK02 ¥150', 6, 'akamine'),
               ('17:15–18:35', 'Umikaji Terrace: the sunset at 17:40 from a west-facing seat, then an early dinner (restaurants to 21:00, last order 20:30)', 'Cash: cards vary by shop', 7, 'umikaji'),
               ('18:45 → 18:58', 'TK02 from 瀬長島ホテル (opposite the hotel entrance) to Akamine station, north exit', '¥150, exact cash', 8, 'home'),
               ('about 19:05 → 19:17', 'Monorail Akamine to Makishi (12 minutes), then seven minutes on foot', '¥290', 8, 'home'),
               ('about 19:25', 'Home: pack, and keep the tax-free receipts with the passport', '', 8, 'home')],
              [('If you miss the 12:30',
                ['The 13:50 gets you to the Peace Memorial Park at about 14:10, the day ends about an hour later, and there is little time at Himeyuri. Do not linger at Okinawa World: a late return also costs the sunset.']),
                ('If no taxi comes at Akamine',
                 ['The TK02 leaves 赤嶺駅前 at 17:30 and reaches the terrace at 17:43, just after the sun has set: go up for the night view and dinner anyway. Later buses at 18:01 and 18:31.'])]))

MD.append(day(6, 'Garden, pottery, fly home', 'dry, cloudy, less certain: check again on the 15th',
              ['Check-out is by 10:00. The lockers at Makishi station take a card or an IC card, not cash.',
               'Monorail at about 17:00: at the international terminal by 17:45 for the 20:15 flight.',
               'At the airport, do the tax-free customs confirmation (kiosk or Visit Japan Web) before you drop your bags.'],
              [('08:30', 'Check out with your bags; bags into a locker at Makishi station (a 28-inch suitcase fits only the extra-large)', '¥600–1,000 by card', 0, 'bags'),
               ('08:47 → 08:59', 'Bus 5 from 安里 to 識名園前', '¥280 in coins', 1, 'shikinaen'),
               ('09:00', 'Shikinaen Garden', '¥400, cash', 1, 'shikinaen'),
               ('10:47 → 11:03', 'Bus 5 back to 安里', '¥280 in coins', 2, 'tsuboya'),
               ('11:10', 'Tsuboya pottery street', '', 2, 'tsuboya'),
               ('12:00', 'Lunch at 金月そば 那覇店', 'About ¥800–1,300', 3, 'lunch'),
               ('13:15', 'Naminoue Shrine and Fukushuen garden', '¥200, cash', 4, 'naminoue'),
               ('15:40', 'Last souvenirs on Kokusai-dori', '', 5, 'souvenirs'),
               ('16:50', 'Bags out of the locker; monorail from Makishi at about 17:00, at the airport station 17:16', '¥320', 6, 'monorail'),
               ('about 17:45', 'International terminal (15–20 minutes on foot from the station)', 'Visit Japan Web QR for the customs confirmation', 6, 'monorail')],
              [('If you miss the 08:47 bus',
                ['The next bus 5 leaves 安里 at 09:06 and reaches the garden at 09:20. Coming back, the bus after the 10:47 is the 11:23.']),
               ('If you are late in town',
                ['A taxi from the apartment to the airport costs about ¥1,950–2,550 and takes 15–25 minutes.'])]))

MD += ['', '## Before you fly (so that nothing on the list above comes as a surprise)', '',
       '- Visit Japan Web: fill it in at [services.digital.go.jp/en/visit-japan-web](https://services.digital.go.jp/en/visit-japan-web/) and keep the QR code on the phone (a screenshot is accepted).',
       '- Shuri Castle: the timed slot for Sun 13 Dec at 12:00, from the castle\'s [ticket page](https://oki-park.jp/shurijo/ticket_guide/).',
       '- Okinawa World: the ¥1,800 web ticket instead of ¥2,000, from [gyokusendo.co.jp](https://gyokusendo.co.jp/) (in Japanese).',
       '- The aquarium: ¥2,180 at the gate by card, or from about US$12.5 on Trip.com (listing "Okinawa Churaumi Aquarium Ticket").',
       '- Taxi apps: DiDi, Uber and GO, each with your card added and tested.', '']

text = '\n'.join(MD) + '\n'
open(os.path.join(OUT, 'THINGS-TO-REMEMBER.md'), 'w', encoding='utf-8').write(text)
if __name__ == '__main__':
    print('wrote THINGS-TO-REMEMBER.md', len(text), 'chars,', text.count('\n'), 'lines')
