# Okinawa without a car — Sat 12 to Thu 17 Dec 2026

Six days from an apartment on Kokusai-dori, at an easy pace, travelling alone, using only the monorail, local buses and one express bus (to the aquarium). No alcohol anywhere in the plan: every meal and evening works with soft drinks, tea or ice cream.
Arrival Sat 12 Dec 2026, 19:20 · Departure Thu 17 Dec 2026, 20:15 (at the airport by 17:45) · Base: Condominio Makishi Annesso (コンドミニオ マキシ アネッソ), 2 minutes from Makishi station. The Annesso has no front desk: check in at the main building, コンドミニオマキシ, 3 minutes away, until 23:00.

Every transit time, fare and walking time below is checked by a program against official tables, and every arrival is compared with the opening hours and the closing day of the place: see [VERIFICATION.md](VERIFICATION.md) (134 checks, all passing).

## Files

| File | What it is |
| --- | --- |
| `okinawa-places.html` | **The picture guide**: every stop of every day with photos, what a guide would point out there (the guide's notes), the Japanese name in brackets, a link to the place's own Google Maps page, what makes it unique, tips, and a card for every bus and monorail ride. Tap any photo to see it larger (tap again to zoom, swipe for the next photo). Day tabs scroll sideways on a phone and stay at the top of the screen. Works in any browser, phone or computer (photos load from Wikimedia Commons, so it needs internet the first time) |
| `okinawa-itinerary-live.html` | **The live map**: the step-by-step itinerary on a real, interactive map (drag, zoom, rotate, satellite, search), with the photo and Google Maps links of the current stop, and each ride card with its fare and way of paying. Day tabs, Back / Next / Play. On a phone the map sits above the step panel; the panel scrolls to each new step and a zoom you chose yourself is kept when you press Next. Needs internet, no account or key |
| `okinawa-itinerary.html` | The same itinerary on built-in map images (works without internet), also with larger photos on tap. On a phone the map stays pinned at the top and Back / Next at the bottom while you read the steps |
| `okinawa-itinerary.kml` | The same stops and lines for Google My Maps (and any app that reads KML); each stop's description carries its Google Maps link, its bus card with the fare and the way of paying, and its phrases |
| `okinawa-itinerary.md` | The plan as plain text, every place name linked to Google Maps, every ride with its destination sign, fare and way of paying |
| `THINGS-TO-REMEMBER.md` | **What to remember, day by day**, and at the end of each day your guide's notes for its stops (what to look for). The file: for each day the things that cannot slip, a three-column timeline (time, what to do, what to have ready), and what to do if it rains, if a bus is missed or if something is closed; plus one box of everyday facts (the apartment, card and cash, bus rules, taxi address, emergency numbers) |
| `okinawa-itinerary.geojson` | Every stop (Point) and every route leg (LineString) with Japanese names, Google Maps links, photo URLs and rides |
| `VERIFICATION.md` | What was checked, against which official source, and what remains uncertain |
| `maps/` | Base-map images for the built-in map (`zoom/`) and the apartment close-up (`condo-map.png`) |
| `photos/` | Local 800 px copies of the photos |
| `_src/` | The build: `days_data.py` (the itinerary, with coordinates and rides), `places.json` (Google Maps places, Japanese names), `photos.json` (photos with authors and licences), `legs_extra.py` + `walklegs.json` (route geometry), the page templates, `itinerary.py` (regenerates everything) and `verify.py` (the checker). `_src/research/` keeps the saved timetables, fare tables and research reports the facts were checked with |

While the pages open on Day 1 today, they open on the current day by themselves as soon as the trip starts (12–17 Dec 2026).

## The days at a glance

Each day runs in one direction: you never walk back the way you came unless the place itself is a there-and-back. Tuesday and Wednesday were swapped on request, so the day before the flight ends in the afternoon: the same weekday buses run, and nothing on either day is closed on its new date.

| Day | Plan | Transport |
| --- | --- | --- |
| Sat 12 Dec 2026 | Land 19:20, monorail, check in by about 21:00, steak supper at the west end of Kokusai-dori, Blue Seal ice cream on the way back | Monorail (16 min, ¥320), walk · about 1 km on foot |
| Sun 13 Dec 2026 | Shuri Castle (timed ticket 12:00), Kinjo stone road, Tamaudun, lunch at EIBUN in Tsuboya, half an hour on Kokusai-dori and its covered arcades (the Sunday pedestrian zone is called off for the 13th: rain is expected), Prefectural Museum 15:30–18:00 (Shuri Castle special exhibition), dinner upstairs at Makishi market | Monorail ¥290 each ride, walk · about 8 km on foot |
| Mon 14 Dec 2026 | Breakfast at 06:45 (morning soba), the 08:40 express bus, Churaumi Aquarium from 11:00: lunch, the tanks, the 13:00 dolphin show and the sea turtles, back inside for the 15:00 whale shark feeding, the lane under the Bise fukugi trees (dry weather), one of three buses back (15:15, 16:15, 17:15), dinner with live Okinawan folk songs at 19:35 | Yanbaru Express Bus ¥1,900 each way, no booking (four buses each morning, hourly back from 13:15 to 17:15) · about 4 km on foot, most of it in the park |
| Tue 15 Dec 2026 | Breakfast at 07:05, then a bus from the doorstep to Zakimi Castle (World Heritage), soba lunch at the 11:00 opening, Yachimun no Sato pottery village, then five hours in American Village: vintage shops, Christmas Land, sunset at the beach, winter lights, steak dinner. American Village is the one plan of the day (your wish of 12 Dec) | Bus 29 out (¥1,180), bus 29 (¥590) and 28 (¥840) back |
| Wed 16 Dec 2026 | Breakfast at 07:20 (pork-tamago onigiri), Gyokusendo cave, Eisa show, buffet lunch at Okinawa World, Peace Memorial Park, Himeyuri museum; back in Naha at 16:46, then the monorail to Akamine and a short taxi up to Umikaji Terrace for the 17:40 sunset and an early dinner; home by about 19:25 | Buses 83 (or 54), 82 ×3, 89 (¥2,490 of buses) · monorail ¥830 · taxi about ¥1,300 · TK02 ¥150 · about 4 km on foot |
| Thu 17 Dec 2026 | Shikinaen, Tsuboya pottery lane, lunch at 金月そば, Naminoue Shrine and Fukushuen, souvenirs on Kokusai-dori 15:40–16:50, monorail at about 17:00 | Naha Bus 5 ¥280 each way, monorail ¥320 · about 8 km on foot |

### American Village, Tuesday 15 Dec: how long and where

About **five hours** (bus in at 14:07, bus out at 19:38). It is a compact loop of roughly 3 km on foot, so nothing is rushed:

1. **14:15 American Depot** (アメリカンデポ, 10:00–21:00), 40 min: vintage clothing upstairs, Okinawan T-shirts and souvenirs downstairs. The Chatan Tourist Information Center by the bus stop (9:00–18:00) has lockers and phone charging.
2. **15:00 Depot Island, blocks A–E** (デポアイランド), 55 min: Yamachu Honpo for Okinawan sweets, warabi-mochi at 甘味処 鎌倉 (last order 19:30), Blue Seal ice cream.
3. **16:00 Seaside Building** (デポアイランドシーサイドビル), 30 min: Christmas Land, a shop that is Christmas all year (2nd floor, until 20:00), and the Angel Wings photo spot on the 3rd-floor terrace.
4. **16:40 Sunset Beach** (北谷公園サンセットビーチ), 70 min: the sun sets at 17:40; the winter lights come on at 17:00.
5. **18:00 Boardwalk and dinner**: back along the lit Depot Island boardwalk to JUMBO STEAK HAN'S (building A, 2nd floor; rump from ¥2,090, last order 22:00), or taco rice at タコライスCafe きじむなぁ (building C). Leave by 19:20 for the 19:38 bus.

If it rains, the Mihama 7 Plex cinema opposite American Depot has afternoon shows. The illumination runs 20 Nov 2026 to 15 Mar 2027, 17:00–24:00, free. There are no fireworks on a Tuesday (they run on Saturdays at 20:00, plus 24 and 25 Dec).

### Is the timing realistic?

Checked on 8 and 9 Dec: every arrival against the opening hours of the place (the table “Opening hours, back-up buses, Google Maps links and monorail stops” in `VERIFICATION.md`), the minutes from one step to the next, and the distance on foot between stops.

| Day | Verdict | What carries no slack |
| --- | --- | --- |
| Sat 12 Dec | Realistic. Nothing depends on an hour except check-in by 23:00 and the steak house's last order at 22:30; 90 minutes at immigration still gives supper at 21:50 | Blue Seal closes about 22:30 (optional) |
| Sun 13 Dec | Realistic, with one soft spot: the wait at EIBUN, which the shop does not publish. A 30-minute wait costs the car-free street and the museum's first half hour | The museum closes at 18:00 (last entry 17:30) |
| Mon 14 Dec | Realistic, with slack: 6 h 30 in the park for about 4 h 45 of sights, the show and the feeding, and lunch, and three buses home. Breakfast is the one early moment: the shop at 06:45, the bus at 08:40 | The 17:15 from 記念公園前 is the last express bus: after it the 117番 at 17:22, then only a taxi (about ¥26,800–28,500) |
| Tue 15 Dec | The morning is brisk: three sights, lunch and 4 km of walking before a bus that comes once | The 13:38 bus from 座喜味入口, the only afternoon bus (next 16:43) |
| Wed 16 Dec | Realistic, but four buses with 6–8 minutes to change; lunch must go straight after the 10:30 show. The evening has one fixed point more: the 16:00 bus 89 is the one that gets you to the terrace before the sunset | The 12:30 bus from 玉泉洞前 (next 13:50, too late for the rest); without a taxi at Akamine the 17:30 TK02 arrives at 17:43, just after the sun has set |
| Thu 17 Dec | Realistic: Fukushuen and the shrine have two hours for about 80 minutes of sight | Not much: bus 5 out at 08:47 has a back-up at 09:06 (garden 09:20), and the 10:47 back has one at 11:23 |

**Changed on 12 Dec** (the day of the flight; after your questions of the morning):

1. **The numbers on the live map were not on their points.** A rule of the page made every number tag a box in the flow instead of a point on the map, so each tag sat lower by the height of the tags before it (up to 300 px on a long day), on a phone and on a computer alike. It is fixed: all 52 steps were measured, and every tag stands within half a pixel of its point, at every zoom from 8 to 17. On a phone the tag of the current step is also moved out from under the Back and Next buttons.
2. **"Bigger map" on the live map** was almost invisible and did nothing (its own style lost to the generic button style, and the state it switched had no style). It works now: the map takes the room of the step panel (on an iPhone 13 from 260 to 418 px), and a second tap gives it back. Since the afternoon it is an icon, as you asked: a round button with the four-corner sign (named "Bigger map" for the screen reader and in the hint under a mouse); when the map is big, the sign becomes the one that brings the panel back.
3. **The chosen day sits in the middle of the strip of day pills** on a phone (the first and the last day too).
4. **The picture guide on a phone:** the photos of a card are a strip to swipe with a finger, one at a time, with dots underneath (a tap still enlarges; a swipe does not open the photo). Two places show a third photo (Blue Seal, Sunset Beach). **Your screenshot of Zakimi Castle showed a fault:** the second photo did not lie flush with the left edge, and a strip of the first photo stayed visible. The cause was in the style sheet (a gap of 2 px on strips of two photos, and a blank after the last photo that was too short for the last photo to reach the edge). It is fixed and measured: every strip of the page scrolls to where its last photo lies flush (within a pixel), and a real scroll over the strip comes to rest exactly on the next photo, with its dot lit.
5. **Japanese names in brackets** after the names in the guide's notes (64 of them, each spelled as an official page or a research report spells it), and **how to say what is Japanese on the ride cards**: every destination sign has its spelling in Latin letters ("say: Unten-koo"), the two Japanese badge names too (yui reeru, yanbaru kyuukoo basu), and every note on a card gives the reading of its Japanese in brackets (喜名経由 (Kina keiyu) · via Kina; 美ら海水族館経由 (Churaumi Suizokukan keiyu) · via Churaumi Aquarium; 終行 (shuukoo: the last bus); 識名牧志線 (Shikina Makishi-sen: the Shikina-Makishi line)). **You said Japanese was still left without English on the ride cards:** every card was read again in the afternoon. The four stops whose English is a translation have their reading on the line where they stand (say: Mihama Amerikan Birejji Iriguchi; say: Autoretto Mooru Ashibinaa; say: Senagajima Hoteru Umikaji Terasu; say: Senagajima Hoteru). 続行, which the timetable does not carry, is gone from the cards of bus 28. **“Run 20” was my English for 便20:** the number of the 16:15 departure in the timetable of the Yanbaru Express Bus (each departure has a number there); it is nothing you need at the stop, and the card now says “Departure no. 20 in the operator’s timetable”. On the final read-through, four monorail cards were also caught carrying the wrong terminus sign (首里 on Shuri/Omoromachi/Furujima → Makishi, and 那覇空港 on Akamine → Makishi), and `verify.py`'s station list was missing 奥武山公園駅 (making Asahibashi → Akamine read "three stops" instead of four): all nine monorail cards now carry the official Yui Rail direction sign (**てだこ浦西**, Tedako-Uranishi, say: Tedako Uranishi northbound — noting that a few trains end at 首里 (Shuri) and still serve Makishi and Shuri — and **那覇空港**, Naha Airport, say: Naha Kuukoo southbound), and `verify.py` checks every monorail direction, sign and stop count against all 19 stations and the operator's saved timetables. A check also reads every ride card and refuses any Japanese name without English and a reading.
6. **Sushi** (report N7): in THINGS-TO-REMEMBER.md, in the box of Saturday (the evening you arrive: both places are open on Saturdays until midnight), with a line in the box of Tuesday; in okinawa-itinerary.md under “Good to know”; and in the KML as an extra folder with two placemarks. 築地男前鮓 国際通り屋台村 (a counter of 8 seats two minutes from your door, sets of 5 or 8 pieces, 17:00–24:00 on weekdays, cards, no bookings) or, if the eight seats are taken, 魚寿司 公設市場総本店 beside the market (16:00–23:00 on weekdays, cards). ちょこっと寿し 桜坂店 is closed on Wednesdays.

7. **Tuesday has one plan: American Village.** You said you definitely want to go there, so the second plan of that day (the outlet mall and Umikaji Terrace) is dropped from every page and file; its data stay in the sources for the record. American Village cannot be missed even if the 07:48 bus is: on weekdays bus 28 leaves the Naha Bus Terminal for 美浜アメリカンビレッジ入口 at 08:45, 09:00, 09:20, 10:00, 10:20, 11:15, 11:35, 12:40, 13:00, 13:20, 13:50, 14:35, 15:30, 16:00 and 17:05, in 20–48 minutes, ¥840.
8. **The Umikaji sunset is on Wednesday, 16 Dec** (your choice among four ways of fitting it in). After the cave and the memorials: the 16:00 bus 89 (Naha Bus Terminal 16:46), four minutes on foot to Asahibashi station, the monorail to Akamine (four stops, 7 minutes, ¥290), a taxi up the hill (3.7 km, about 10 minutes, about ¥1,300; order it on DiDi or Uber as the train leaves Asahibashi), on the terrace by 17:15 for the sunset at 17:40, an early dinner there (restaurants to 21:00, last order 20:30; cards vary by shop, so carry cash), back by the TK02 at 18:45 and the monorail (bound for てだこ浦西 Tedako-Uranishi), home about 19:25. Without a taxi: the TK02 at 17:30 arrives at 17:43, just after the sun has set. Wednesday is the driest day of the week (30 %). The evening costs about ¥2,300 more than going home directly.
9. **The weather read again on 12 Dec** (forecast of Thu 11 Dec, 17:00, Japan Meteorological Agency; report N8): nothing moves a day. Rain late on Sat 12 (50 % in the evening); rain likely on Sun 13 (80 %) and Mon 14 (80 %); dry and cloudy from Tue 15 to Thu 17 (30, 30 and 40 %); 20–26 °C; no heavy-rain or typhoon outlook for 13–16 Dec. The tables and notes carry this forecast now. Two notes for Sunday: the pedestrian zone of Kokusai-dori is still cancelled for 13 Dec, and an air show at the Naha air base that day puts the monorail on a special timetable, with full trains toward the airport before it and after 15:00 (your rides that day go the other way).
10. **The other tickets** (asked on 12 Dec): one can sell out, the timed ticket for the interior of Shuri Castle (first come, first served for each half-hour). Book it now: the castle’s own congestion forecast calls 12:00–14:00 the quietest part of the day, which is your slot. The museum’s exhibition, Himeyuri and Okinawa World are tickets of the counter on the day, with no time slot.

**Changed on 11 Dec** (the guide's notes, and three lines of the plan):

1. **The guide's notes at every stop.** Each place that has something to show now carries what a guide would say on arrival and the points to look for there: two to four on the page shown in the chat, two to six on the saved pages, the same in `okinawa-itinerary.md` and at the end of each day of `THINGS-TO-REMEMBER.md`. 32 stops have notes; rides, bus stops and the steps of coming and going have none, on purpose. Every fact comes from a checked source: seven new research reports (N0 to N6), each quote looked for again on its page by a script. Candidates that the research refuted were left out, and three lines of the plan were corrected (below).
2. **Sun 13: no pedestrian zone on Kokusai-dori.** The shopping-street federation has called off the Sunday transit mall for 13 Dec because bad weather is expected. The step is now "Kokusai-dori: the Miracle Mile"; the walk goes through the covered market streets south of it. The day keeps its order.
3. **Two wordings.** The walls along the Kinjo stone road are "old stone walls" (no official page names the material). Tsuboya has about fifty kilns, shops and cafés, some twenty of them potteries, and the old kiln 南ヌ窯 is no longer fired.

**Changed on 10 Dec** (the weather forecast, and one fact of the aquarium):

1. **Mon 14: the order of the afternoon.** The whale sharks are fed at 15:00 and 17:00 (the aquarium's schedule); the 17:00 does not fit the last bus, and the plan had you at the dolphin show at 15:00. Now: lunch and the tanks from 11:00, the **13:00 dolphin show** with the sea turtles next door, back inside for the **15:00 feeding** (at the tank by 14:40), the Bise lane after it in dry weather, at the bus stop by 16:40.
2. **Weather** (forecast of Thu 10 Dec, Japan Meteorological Agency): rain likely on **Sun 13** (80 %) and **Mon 14** (80 %), dry from Tuesday; warmer than usual, 23–27 °C by day. The day order stays: Monday is mostly indoors anyway, and Sunday keeps its two indoor hours (the main hall and the museum). Tips for rain were added to Saturday, Sunday and Monday, and the guide's weather note now gives the forecast instead of the climate average.
3. **New file `THINGS-TO-REMEMBER.md`**: the day-by-day reminders (what cannot slip, timeline, what to have ready, what to do if it rains or a bus is missed).

**Changed on 9 Dec** (after your questions; each is in the pages and files):

1. **Mon 14: the coach tour is gone.** The day is the aquarium by Yanbaru Express Bus: breakfast at 06:45, the 08:40 bus (at the park 10:45), lunch and the tank, the 15:00 dolphin show, sea turtles, the Bise lane, a bus back at 15:15, 16:15 or 17:15, dinner at 19:35. The bus leaves Naha four times each morning (06:40, 08:40, 10:20, 11:40) and comes back hourly from 13:15 to 17:15. Missed the last one: the 117番 at 17:22 from the same stop, then a taxi at about ¥26,800–28,500. A later start would mean the 10:20 bus (at the park 12:25: 4 h 50 there and one bus home): you chose the 08:40.
2. **Breakfast** is a step of its own now: Monday 06:45 at Hanahana Shoten 花はな商店 (from 6:30, the only proper meal that early), Tuesday 07:05 at Hanahana again or at Potama (from 7:00), Wednesday 07:20 at Potama ポーたま 牧志市場店 – each with its photo, Japanese name and Google Maps link.
3. **Tue 15, Plan B is a different day.** Outlet mall first (11:28–15:05), then Umikaji Terrace for the planes and the sunset (15:35–18:10), home by 18:55. In rain: stay in the outlet for the lights and take the 17:57 TK02 home. Before, Plan B went to the terrace first and was called the rainy-day plan; the terrace is open-air.
4. **Visit Japan Web** is the first item of “Do these first”, with the link, the screens, and what to type for the apartment.
5. **Taxis:** how to get one (app first), and what each ride of the plan would cost.
6. **Tickets:** where to buy each one – the aquarium on Trip.com or at the gate, Okinawa World on the park’s own site, everything else at the gate – and which ones are cash only.
7. **Three monorail rides were described with too few stops.** Makishi → Kenchō-mae is two stops (it said one), Asahibashi → Makishi is three (it said one), Makishi → Akamine is seven (it said four; six until the evening of 12 Dec, when 奥武山公園駅 was found to be missing from the checker's list of stations, see "Changed on 12 Dec", item 5). Corrected, and a check now counts every “N stops” of the plan against the station order.
8. **Thu 17: the shisa workshop takes about 50 minutes, not 30,** so it does not fit the souvenir hour before the 17:00 train.
9. **Cash only:** Tamaudun (¥300), Shikinaen (¥400) and Fukushuen (¥200) are now listed as cash; keep ¥1,700 on Sunday in case the museum refuses your card. The sunset on Tuesday is 17:40 (it said 17:39).
10. **On the phone:** the copy button is an icon now, with a directions icon beside it; after a tap it turns into a green “Copied” pill. Every control on all three pages is at least 44 px (the day tabs, the collapsible headers, the step rows and zoom buttons of the map pages, the map markers and one-line name links were smaller), and nothing sticks out sideways down to a 320 px screen.
11. **The chat guide shows Tuesday’s Plan B** as well now (before, it was only in the saved files), and a short “Good to know” list with breakfast, taxis and tickets.

**Changed on 8 Dec** (each is in the pages and files):

1. **Sun 13, museum:** arrival 15:30 instead of 16:00, so 2 h 30 instead of 2 h before it closes at 18:00. The car-free Kokusai-dori before it is now half an hour instead of an hour. The museum also holds the special exhibition “Shuri Castle: the Royal Castle of Ryukyu” since 1 Dec (¥1,200; a 1-day passport for all three exhibitions is ¥1,700). For a third hour, book the castle's 11:00 slot instead of 12:00.
2. **Tue 15:** castle 75 min instead of 90, lunch at Zakimi Soba at its 11:00 opening instead of 11:15, the pottery village 55 min instead of 45. You now reach the bus stop by 13:27 for the 13:38 bus (before: 13:32). The Yuntanza Museum at the castle (¥500) no longer fits.
3. **Thu 17:** the last stop was labelled 15:15 for 1 h 30, which ran to 17:08, past the 17:00 train. It is now what it always was in practice: souvenirs 15:40–16:50.
4. **Mon 14, coach:** the sweet-shop stop was corrected to Okashi Goten's **Onna** branch. This no longer applies: the coach day was replaced on 9 Dec by the express-bus day (see above).

Days 2, 4 and 6 have about 8 km of walking between stops each (about 10 km with what you walk inside the sights); Day 5 has under 3 km.

## Meals: the specific shops

| Day | Meal | Shop | What to order |
| --- | --- | --- | --- |
| Sat 12 | Late supper | Steak House 88 国際通り西口店 (ステーキハウス88) | Any steak set: soup, salad and rice bar included. Without beef: grilled chicken steak (about ¥1,000), hamburg, shrimp, tacos or taco rice |
| Sun 13 | Lunch | OKINAWA SOBA EIBUN (オキナワ ソバ エイブン), Tsuboya | The standard Okinawa soba with braised pork, a raw egg on the side if you like. Put your name on the list at the door, or book a time online in advance |
| Sun 13 | Dinner | きらく食堂 or 沖縄料理 次郎坊, 2nd floor of Makishi Public Market | Buy fish and sea grapes downstairs and have きらく cook them, or order goya champuru and a soba set at 次郎坊 |
| Mon 14 | Breakfast | Hanahana Shoten 花はな商店 | 朝そば (about ¥780) or 朝そば定食 (about ¥880: a small soba, jūshī rice and a side dish); ticket machine, cash only; open from 6:30, closed Wednesdays |
| Mon 14 | Lunch | Restaurant Inoh (レストラン「イノー」), 4th floor of the aquarium, or the Ocean Blue café by the tank | A late lunch from about 14:20: buffet with a view of the sea, ¥2,600, 11:00–16:00 (last order 15:30); café 8:30–18:00 |
| Mon 14 | Dinner | わらゆい 国際通り | Okinawan cooking while sanshin players sing; be seated for the 20:00 show |
| Tue 15 | Breakfast | Hanahana Shoten 花はな商店 | 朝そば (about ¥780) or 朝そば定食 (about ¥880: a small soba, jūshī rice and a side dish); ticket machine, cash only; open from 6:30, closed Wednesdays |
| Tue 15 | Lunch | Zakimi Soba (座喜味そば) | Okinawa soba, sōki soba or salt soft-cartilage soba, with jūshī; cash or PayPay |
| Tue 15 | Dinner | JUMBO STEAK HAN'S 美浜店 (ジャンボステーキハンズ) or タコライスCafe きじむなぁ | Rump steak from about ¥2,000; without beef: chicken steak (300 g, ¥1,790 before tax), hamburg from ¥1,190 or an あぐー pork loin steak. At きじむなぁ: the omu-taco (omelette taco rice) |
| Wed 16 | Dinner | Umikaji Terrace (瀬長島ウミカジテラス) | Early dinner from about 17:50, before the 18:45 bus: Okinawa soba, taco rice, pancakes, pizza, or the alcohol-free cocktail bar n.alc.0; restaurants to 21:00 (last order 20:30); cards vary by shop, so pay cash |
| Wed 16 | Breakfast | Potama, Makishi Market shop (ポーたま 牧志市場店) | One or two pork-tamago onigiri (ポーたま, ¥450 each), made after you order and eaten in the area opposite the shop; cash; open from 7:00 every day |
| Wed 16 | Lunch | Buffet ちゅら島 at Okinawa World (健食バイキングちゅら島) | ¥1,980 with soft drinks, 11:00–15:00 (last order 14:30) |
| Wed 16 | Supper (if hungry after 19:25) | Taira Seimenjo (タイラ製麺所 沖縄 国際通り店) | A bowl of Okinawa soba next to the apartment until 22:00 |
| Thu 17 | Lunch | 金月そば 那覇店 (Kintiti Soba) | 金月そば (about ¥1,200), 炙り軟骨ソーキそば (about ¥1,100) or 沖縄そば (about ¥850), with jūshī; closed Mondays |

## Every bus at a glance

The destination sign is what to look for on the front of the bus (and what to type into Google Maps if your bus number does not turn up). Take a ticket when you board outside central Naha and pay the driver when you get off. How you can pay depends on the bus (see “Paying” below): cash works everywhere, but the fare box gives no change. The last column says how each fare can be paid; the same line stands on every ride card of the pages.

| Day | Bus | Destination sign | Board | Get off | Leaves → arrives | Fare | How you pay |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Mon 14 Dec | Yanbaru Express Bus, 空港線 | 美ら海水族館・運天港 (Unten Port via the aquarium) | 県庁北口 Kenchō-kitaguchi, in front of Palette Kumoji | 記念公園前 Kinen-Koen-mae | 08:40 → 10:45 (also 06:40, 10:20, 11:40) | ¥1,900 | Card by touch (credit cards), Suica or PASMO, or cash; paid to the driver when you board |
| Mon 14 Dec | Yanbaru Express Bus | 那覇空港 (Naha Airport) | 記念公園前 (the stop on the park side of the road) | 古島駅前 Furujima (then the monorail to Makishi) | 17:15 → 19:12 (last bus; before it 15:15 and 16:15 → 18:12) | ¥1,900 | Card by touch (credit cards), Suica or PASMO, or cash; paid to the driver when you board |
| Tue 15 Dec | 29 (喜名経由) | 読谷バスターミナル Yomitan Bus Terminal | 牧志 Makishi, outside the door | 座喜味 Zakimi | 07:48 → 09:12 (the only morning bus via Zakimi) | ¥1,180 | Exact cash, or card by touch when you board and again when you get off · the ¥1,000 note goes in through the driver's separate slot |
| Tue 15 Dec | 29 | 那覇バスターミナル | 座喜味入口 Zakimi-iriguchi | 美浜アメリカンビレッジ入口 Mihama American Village Entrance | 13:38 → 14:07 (next 16:43) | ¥590 | Exact cash, or card by touch when you board and again when you get off · No Suica |
| Tue 15 Dec | 28 | 那覇バスターミナル | 美浜アメリカンビレッジ入口 | 那覇バスターミナル (県庁北口 20:27) | 19:38 → 20:30 (also 19:10; later 20:10, 20:35) | ¥840 | Exact cash, or card by touch when you board and again when you get off · No Suica |
| Wed 16 Dec | 83 (or 54) | 玉泉洞前 Gyokusendo-mae | 那覇バスターミナル Naha Bus Terminal | 玉泉洞前 | 08:30 → 09:30 | ¥670 | Exact cash: no cards, no Suica · ¥1,000 notes and coins can be changed on board |
| Wed 16 Dec | 82 | 糸満バスターミナル Itoman Bus Terminal | 玉泉洞前 | 平和祈念堂入口 Heiwa-Kinen-dō-iriguchi | 12:30 → 12:51 | ¥490 | Exact cash: no cards, no Suica · ¥1,000 notes and coins can be changed on board |
| Wed 16 Dec | 82 | 糸満バスターミナル | 平和祈念堂入口 | ひめゆりの塔前 Himeyuri-no-tō-mae | 14:11 → 14:19 | ¥340 | Exact cash: no cards, no Suica · ¥1,000 notes and coins can be changed on board |
| Wed 16 Dec | 82 | 糸満バスターミナル | ひめゆりの塔前 | 糸満バスターミナル | 15:34 → 15:52 | ¥320 | Exact cash: no cards, no Suica · ¥1,000 notes and coins can be changed on board |
| Wed 16 Dec | 89 | 那覇バスターミナル | 糸満バスターミナル | 那覇バスターミナル | 16:00 → 16:46 (not the 16:55, which detours) | ¥670 | Exact cash: no cards, no Suica · ¥1,000 notes and coins can be changed on board |
| Wed 16 Dec | Monorail (ゆいレール) | 那覇空港 (Naha Airport; say: Naha Kuukoo) | 旭橋駅 Asahibashi Station | 赤嶺駅 Akamine Station | about 16:56 → 17:03 | ¥290 | Tap your contactless Mastercard at the gate |
| Wed 16 Dec | Taxi | — | Akamine station, south exit | Umikaji Terrace | about 17:05 → 17:15 | about ¥1,300 | Cash (cards depend on the firm); order it on DiDi or Uber as the train leaves Asahibashi |
| Wed 16 Dec | TK02, if no taxi comes | 琉球ホテル＆リゾート名城ビーチ (for Itoman; say: Ryuukyuu Hoteru ando Rizooto Nashiro Biichi) | 赤嶺駅前 Akamine station | 瀬長島ホテル ウミカジテラス Umikaji Terrace (say: Senagajima Hoteru Umikaji Terasu) | 17:30 → 17:43 (before it 16:55 → 17:08) | ¥150 | Exact cash: its readers take no Mastercard and no IC card |
| Wed 16 Dec | TK02 | 国際通り入口 Kokusai-dori Entrance (say: Kokusai-doori Iriguchi) | 瀬長島ホテル Umikaji Terrace (opposite the hotel entrance) | 赤嶺駅 Akamine station, north exit | 18:45 → 18:58 (later 19:15, 19:45) | ¥150 | Exact cash: its readers take no Mastercard and no IC card |
| Wed 16 Dec | Monorail | てだこ浦西 (Tedako-Uranishi; say: Tedako Uranishi) | 赤嶺駅 Akamine Station | 牧志駅 Makishi Station | about 19:05 → 19:17 | ¥290 | Tap your contactless Mastercard at the gate |
| Thu 17 Dec | 5 (識名牧志線) | 新川営業所 Arakawa Depot | 安里 Asato | 識名園前 Shikinaen-mae | 08:47 → 08:59 | ¥280 | ¥280 in coins as you board, or change a ¥1,000 note first · no cards, no Suica |
| Thu 17 Dec | 5 | 三重城 Mie-gusuku | 識名園前 | 安里 | 10:47 → 11:03 | ¥280 | ¥280 in coins as you board, or change a ¥1,000 note first · no cards, no Suica |

**Monorail (Yui Rail)**: airport → Makishi 16 min ¥320 · Makishi → Shuri 11 min ¥290 · Makishi → Asahibashi 5 min ¥250 · Asahibashi → Akamine 7 min ¥290 (four stops) · Omoromachi → Makishi 3 min ¥250 (two stops) · Kenchō-mae → Makishi 3 min ¥250 (two stops) · Asahibashi → Makishi 5 min ¥250 (three stops) · Furujima → Makishi 5 min ¥250 (three stops) · Kenchō-mae → Shuri 14 min ¥320 · Makishi → Akamine 12 min ¥290 (seven stops). Trains run every 6–8 minutes by day; the last one leaves the airport at 23:30. Suica, PASMO and contactless cards (credit and debit) work at every gate, so the monorail needs no ticket and no Suica if you tap your card.

## Paying: cards, cash and PayPay

**Suica in one line.** Suica and PASMO work on the monorail and on the Yanbaru Express Bus, and on nothing else of this trip. No Okinawa local bus takes them (buses 5, 28, 29, 83, 54, 82 and 89 use the local OKICA card instead), and the TK02 takes no IC card at all. The monorail's gates also take your contactless Mastercard, so you do not need a Suica for this trip; one you already have is simply another way through the same gates.

| Where | What works for you |
| --- | --- |
| Monorail (Yui Rail) | Tap your contactless Mastercard at the gate. Suica and PASMO work too, or buy a ticket from the machine |
| Yanbaru Express Bus (Mon 14 Dec) | Tap your contactless Mastercard. Suica or PASMO work too, or pay the driver in cash |
| Buses 28 and 29 (Tue 15 Dec) | Exact cash, or tap your contactless Mastercard when you board and again when you get off (only buses with the touch-payment sticker, so keep the fare in cash as well). No Suica. On bus 29's ¥1,180 ride the ¥1,000 note goes in through a separate slot by the driver |
| Buses 83, 54, 82, 89 (Wed 16 Dec) | Exact cash only: no cards, no Suica. The changer by the driver takes ¥1,000 notes and ¥500, ¥100 and ¥50 coins, never ¥5,000 or ¥10,000 notes. Fares of that day: ¥2,490 |
| Bus 5 (Thu 17 Dec) | ¥280 in coins as you board, or change a ¥1,000 note in the machine by the driver first. No cards, no Suica |
| TK02 Umikaji Liner (Wed 16 Dec) | Exact cash: ¥150 each way. Its readers take Visa, JCB, American Express and Diners, not Mastercard, and no IC card |
| Taxi from Akamine station up to Umikaji Terrace (Wed 16 Dec) | About ¥1,300 for 3.7 km, paid in cash (cards depend on the firm). Order it on DiDi or Uber as the train leaves Asahibashi |
| Cash only (no cards) | The Peace museum's exhibition room (¥300); Zakimi Soba (cash or PayPay) |

Every line of this table stands on the ride card of that ride in all the pages. The sources are the operators' own pages (yui-rail.co.jp, yanbaru-expressbus.com, daiichibus.co.jp for Ryukyu Bus and Naha Bus, okinawabus.com, tokyobus.jp) and the prefecture's table of cashless payments (kotsu-okinawa.org); the quotes are in `_src/research/verify/E_paypay_cards_pottery.md`.

**PayPay** is Japan's own QR-code payment app. You scan the shop's code, or the shop scans yours, and the money leaves a funding source registered in the app: a Japanese bank account, a PayPay balance or a credit card issued in Japan. Opening an account needs a Japanese mobile number, and the help pages say cards issued abroad cannot necessarily be registered. So it is not an option with a non-Japanese Mastercard debit card: pay cash where a shop takes "cash or PayPay" only.

One way in for visitors is the reverse direction: wallet apps that belong to the Alipay+ network (Alipay, AlipayHK, Kakao Pay, Toss, GCash and others; PayPay names 36 services from 17 countries) can scan the PayPay code at shops enrolled for Alipay+, though not every PayPay shop is.

**Your Mastercard debit card** works by touch where a contactless card is accepted: the monorail, the Yanbaru Express Bus and buses 28 and 29. No operator states in words that cards issued abroad are accepted, and none excludes them. Have cash for everything else.

### Breaking a big note

The buses need about ¥5,810 in cash (¥2,490 of local buses plus ¥150 for the TK02 on Wednesday, ¥560 on Thursday, and ¥2,610 on Tuesday unless your card is tapped on buses 28 and 29), plus about ¥1,300 for the Wednesday evening taxi and about ¥3,300 more for small entrance fees and the soba lunch is safer in cash. Two ¥10,000 notes, one broken into ¥1,000 notes and coins and the second kept as a reserve (including Wednesday's terrace dinner), cover all of it. Where to break one:

1. **A shop till, by buying something small.** This is the normal way, and the first night offers it: Don Quijote (ドン・キホーテ 国際通り店), passed on the way back from supper, is open 9:00–5:00. Pay for breakfast with a ¥10,000 note and the change comes in ¥1,000 notes and coins. Convenience-store tills are not exchange counters (FamilyMart states that its shops do not change money as a rule), so buy a drink rather than ask for change.
2. **On the local buses, a ¥1,000 note only.** All three companies of this plan (Ryukyu Bus, Naha Bus, Okinawa Bus) have a changer by the driver's seat that takes ¥1,000 notes and ¥500, ¥100 and ¥50 coins. It never takes ¥2,000, ¥5,000 or ¥10,000 notes. The TK02 publishes nothing about change, so have its fares exact.
3. **An ATM, if you take out cash with your card.** 7-Eleven ATMs take Mastercard around the clock; one is in the international terminal, 1F, when you land. Ask for ¥9,000 rather than ¥10,000: Seven Bank pays out any amount under ¥10,000 in ¥1,000 notes, while a round ¥10,000 comes as one ¥10,000 note. Each withdrawal carries a fee (the ATM's and your bank's). An ATM cannot change a note you already hold.
4. **Bank counters** change notes on weekdays until about 15:00, sometimes with a fee for people without an account; post offices do it only together with a withdrawal from a Japan Post Bank account. Not needed if the first night goes as in 1.

Sources: daiichibus.co.jp (“バス車内では千円札・500円玉・100円玉・50円玉の両替はできます”, “２千円以上の紙幣の両替はできません”), okinawabus.com (“coins and 1,000 yen bills can be exchanged at the money-changing machine next to the driver's seat … does not accept 5,000 yen-bills or 10,000 yen-bills”), inq.family.co.jp (FAQ 14035), sevenbank.co.jp and its FAQ; quotes and links in `_src/research/verify/F_breaking_notes.md`.

## Using it on the trip

- **Picture guide** (`okinawa-places.html`): pick the day in the tab bar (swipe it sideways on a phone). Tap a photo to open it across the screen; tap it again to zoom and pan, swipe left or right for the next photo, tap beside it or on ✕ to close. Every place name opens the place in Google Maps. By every name stand two icon buttons, 44 px square on a phone: the **arrow** opens Google Maps with the route from where you are to that place (on foot for a walking step, by public transport otherwise), and the **copy icon** puts “English name（日本語）” on the clipboard, to paste into Google Maps, a booking form or a message; it turns into a green “Copied” pill for a moment. Each ride card shows the route number, the destination sign, where to board and get off, the fare, a “Pay:” line that says whether your card or Suica works on that ride or whether it is exact cash, and a **Bus times in Google Maps** link that opens that leg from the boarding stop to the getting-off stop, with its departures and the alternatives if the bus is missed. The two map pages have the same two icons in the step panel, and the live map also its own Google Maps buttons. Every control of the three pages is at least 44 px on a phone, and nothing sticks out sideways down to a 320 px screen.
- **Live map** (`okinawa-itinerary-live.html`): pick a day, then *Next step*. A ride is shown whole; when you set off on foot the view settles at street level; nothing moves while the next stop is already on screen, and a zoom you chose yourself is always kept (the view only glides). Earlier stops stay as small numbers. Each ride card in the panel carries its fare and its way of paying. Links like `…live.html#d5s3` jump to day 5, step 3. *This stop in Google Maps* opens the place; *Directions for this step / day* opens Google Maps directions.
- Both pages open on the current day during the trip. The text of the picture guide is inside the file; its photos load from Wikimedia Commons, and the live map's tiles load from the internet, so allow a connection (or cache the page once in the browser).
- **On an iPhone.** All browsers on an iPhone use Safari's engine, so another browser app will not change how the pages behave; what matters is how the file is opened. Opened from the Files app, a page appears in Apple's Quick Look preview: it displays and its buttons work, but links may not hand over to the Maps app, and it cannot be added to the Home Screen. For the full behaviour, open the pages in Safari from a hosted copy (any static host: GitHub Pages, Netlify Drop, a shared folder with a direct link) and use *Share → Add to Home Screen*, so each page gets its own icon and opens full-screen. The pages were tested in desktop WebKit with an iPhone 13 profile, not on a physical phone.
- A cheap way to carry them: AirDrop or e-mail the folder to your phone, or keep it in Drive. For the Google Maps app itself, import the KML (below).

## Talking to people: the phrasebook

Every step where you have to talk to somebody (a restaurant, a shop, the market kitchens, the apartment, a ticket counter, a bus or taxi) carries a bar, **🗣 Talk to the staff · N phrases**, collapsed by default so the page stays uncluttered.

- Tap the bar to open the list. Each line shows the Japanese, how to say it in the alphabet (the middle line) and the English meaning. A long vowel is written double (oo, uu), so read it as it is written: every vowel short (a as in ah, i as in ee, u as in oo, e as in eh, o as in oh), a double vowel held a little longer.
- Tap a line and the phrase fills the screen in large type for the staff to read. Turn the phone sideways for the widest view. ‹ and › step through the phrases of that step, ✕ closes.
- The lists are chosen per stop: the bus steps name the stop you are going to, the market has “please cook this”, the hotel has check-in and luggage, and the restaurant list says that you do not drink alcohol and lists foods you may not be able to eat.
- The whole phrasebook (127 phrases in 12 groups, including what staff may say to you and what to say if something goes wrong) is at the end of the picture guide under **Phrasebook**, also collapsed.
- The same lists sit in the step panel of both map pages and in the stop descriptions of the KML and the text file.
- A phrase to say to a bus driver names the stop you are going to, filled in for that ride: `Kono basu wa “Gyokusendoo-mae” ni ikimasu ka?` (Does this bus go to Gyokusendo-mae?).

## Carrying it in the Google Maps app (Google My Maps)

1. Copy `okinawa-itinerary.kml` to your phone (AirDrop, Drive, e-mail…).
2. Open mymaps.google.com in a browser and sign in with your Google account.
3. *Create a new map* → under “Untitled layer” click *Import* → choose the KML.
4. The stops appear numbered per day with the descriptions; the lines are coloured by mode. In the Google Maps app your map is listed under *Saved → Maps* (if that section is missing, use the My Maps website in the phone's browser).

My Maps flattens the day folders into one layer (the names keep “Day n”) and shows bus lines as drawn, so they stay approximate there.

## Do these first

1. **Visit Japan Web** (immigration and customs): open [services.digital.go.jp/en/visit-japan-web](https://services.digital.go.jp/en/visit-japan-web/), click “Start using the service now” (the form is at [vjw.digital.go.jp](https://www.vjw.digital.go.jp/)), create an account with your e-mail address, and “Your Details”: scan or type your passport. Then “Register new planned entry/return”: arrival 12/12/2026, airline and flight number, and the apartment: postal code **9000013**, OKINAWA, NAHA, **MAKISHI 2-7-2-2**, **CONDOMINIO MAKISHI ANNESSO**, phone **0988663030**. Then “Immigration clearance and Customs declaration”: tourism, 5 days, the yes/no questions, and “Display QR Code”. One code covers immigration and customs; a screenshot is accepted; it is free, and there is no app. Show it with your passport at the immigration counter at Naha, then scan both at the customs terminal. It can all be done now; the paper forms are still accepted if the code fails.
2. **Shuri Castle main-hall ticket**: timed online ticket for Sun 13 Dec around 12:00, ¥1,000, from the castle’s ticket page (oki-park.jp/shurijo/ticket_guide; its “購入する” button leads to the booking site Webket; an account is needed; Visa, Mastercard or JCB, or PayPay). Slots are 30 minutes apart; any slot from 11:00 to 13:00 keeps the day, and 11:00 gives the museum a third hour. The date and time can be changed free until the day before.
3. **Tickets that are cheaper online**: Okinawa World, ¥1,800 instead of ¥2,000, on the park’s own web-ticket site (the “WEB前売チケット” link on gyokusendo.co.jp, in Japanese; free cancellation until 16:00 on the day). The aquarium is optional: ¥2,180 at the gate with your Mastercard, or from about US$12.5 (about ¥2,010) on Trip.com (search “Churaumi” → “Okinawa Churaumi Aquarium” → Tickets → “Okinawa Churaumi Aquarium Ticket” → Adult → Mon 14 Dec; the QR code is read at the entrance gate; no refund). Above US$13.6 it is not worth it. Everything else is paid at the gate.
4. **Monday needs no booking**: the Yanbaru Express Bus is paid on board (¥1,900 in cash, by contactless credit card or with Suica).
5. Check-in at the apartment: arrival about 21:00, at the main building コンドミニオマキシ until 23:00.
6. Tuesday needs nothing in advance: the buses are paid on board (¥1,180 in cash, or tap your contactless card on a bus with the touch sticker).

### Taxis, if a plan fails

Yes, you can get one, but arrange it by app: before the trip install DiDi (the most cars in Okinawa, English, cash in the car or a card in the app), Uber and GO, and register your Mastercard debit card in each to see that it is accepted (in GO a card is compulsory: an account on a foreign number cannot pay the driver). Without an app: the taxi stand at Makishi station, or ask the staff where you are to phone one, which is normal at the sights (about a ¥300 dispatch fee). By phone, from a Japanese number: Okito 098-946-5005 (English line 0120-23-5477), MK 098-969-5400. Fares since 24 Aug 2026: ¥650 for the first 1.65 km, then ¥100 per 350 m, plus 20% from 22:00 to 05:00. Cash always; cards depend on the firm. To the apartment, roughly: Kenchō-kitaguchi ¥650–850 · Naminoue shrine ¥950–1,250 · Shikinaen (to Makishi station) ¥1,150–1,550 · the airport ¥1,950–2,550 · American Village ¥4,850–5,750 · Himeyuri ¥5,450–6,100 · Zakimi ¥8,250–9,400 · the aquarium ¥26,800–28,500 (2–2½ hours), which is why Monday names the 17:22 bus 117 first.

## Travelling alone, and not drinking

Every price in these files is for one person and nothing carries a single supplement (the apartment is one unit). The places you eat at welcome one person easily: counters at the soba shops, shared tables at the market kitchens, steak houses with table or counter seats, and a live-music restaurant that takes single guests. No evening in the plan depends on alcohol: the arrival night is a steak and ice cream, Monday evening is Okinawan food with sanshin folk songs (order tea or a soft drink there), and American Village ends with steak or taco rice and an optional root-beer float.

Each day names its last bus and a later one. Carry some cash: the Peace museum's exhibition room (¥300), Tamaudun (¥300), Shikinaen (¥400), Fukushuen (¥200), Zakimi Soba (cash or PayPay) and the three breakfast places take no credit cards, and the buses of Wednesday and Thursday take no cards at all. How much, and how to break a ¥10,000 note, is under “Paying” above. The Makishi lockers are cashless only (medium 57 cm high ¥600, large 35 × 68 × 87 cm ¥800, extra-large 35 × 68 × 117 cm ¥1,000; a 28-inch suitcase fits only the extra-large).

## Sources

- Map data © OpenStreetMap contributors, ODbL 1.0 — https://www.openstreetmap.org/copyright. Live tiles and styles: OpenFreeMap / OpenMapTiles; satellite imagery © Esri, Maxar, Earthstar Geographics. Built-in map images: OpenMapTiles with the municipality boundaries from OpenStreetMap.
- Photos: Wikimedia Commons, each credited under the picture with its author and licence (CC BY, CC BY-SA, CC0 or public domain). Where no free photo of a shop or restaurant exists, the picture shows the kind of food or room and says so.
- Walking routes: FOSSGIS routing service (routed-foot); road lines: OSRM; monorail alignment: OpenStreetMap.
- Timing and booking: okimu.jp (museum hours, prices, special exhibition); oki-park.jp/shurijo (ticket page and timed slots); trip.com (the aquarium and Okinawa World listings; reports G and I).
- Ways of paying and breaking notes: kotsu-okinawa.org (table of cashless payments), yui-rail.co.jp, yanbaru-expressbus.com, daiichibus.co.jp, okinawabus.com, tokyobus.jp; inq.family.co.jp and sevenbank.co.jp (report F).
- Times and fares: yui-rail.co.jp; yanbaru-expressbus.com (timetable, fare tables and ways of paying); kotsu-okinawa.org (weekday timetables, revision of 19 Oct 2026 for routes 28, 29, 89, 228); Okinawa Bus route 29 zone fare table and Ryukyu Bus route 82 zone fare table; tokyobus.jp (TK01/TK02, timetable new from Aug 2026, and the stop poster at Akamine); daiichibus.co.jp (the 117番 back-up).
- Opening hours, prices and closures: oki-park.jp/shurijo, okimu.jp, makishi-public-market.jp, tairaseimen.com, kintitisoba.com, churaumi.okinawa, gyokusendo.co.jp, peace-museum.okinawa.jp, himeyuri.or.jp, manzamo.jp, okashigoten.co.jp, yuntanza-museum.jp, vill.yomitan.okinawa.jp, yomitan-kankou.jp, zakimisoba.com, okinawa-americanvillage.com, depot-island.co.jp, steak-hans.jp, awok.co.jp, visitokinawajapan.com, umikajiterrace.com, ashibinaa.com, naha-navi.or.jp, naminouegu.jp, fksn-okinawa.jp, s88.co.jp, warayui.owst.jp, yapparigroup.jp, blueseal.co.jp, donki.com, condominiumio-makishi.com. The research reports with a quote and a link for each fact are in `_src/research/verify/`.
- 9 Dec 2026 (the follow-up questions): services.digital.go.jp and vjw.digital.go.jp (Visit Japan Web); ogb.go.jp (taxi fares in force since 24 Aug 2026); hanahanashoten.com, porktamago.com and makishi-public-market.jp (breakfast); umikajiterrace.com and ashibinaa.com; churaumi.okinawa and oki-park.jp (aquarium hours, dolphin show, the operators’ bus tables); eco.mtk.nao.ac.jp (sunset). Reports H to M in `_src/research/verify/`.
- Everything was checked in early December 2026; re-check before travelling.

## Regenerating and checking

`python3 _src/itinerary.py` rebuilds every file in this folder from `days_data.py`, `places.json`, `photos.json` and `walklegs.json`, and checks that every page script parses.
`python3 _src/verify.py` checks every ride time, fare and walking time against the saved official tables, every arrival against the opening hours and closing days of the place, every back-up bus named in the plan against the saved timetable, every “N stops” of a monorail ride against the station order, that every step is complete and names a known place, that every ride knows its stops for its Google Maps link, that every phrase has its alphabet spelling, and that the way of paying on each ride card fits its route; `python3 _src/make_verification.py` writes `VERIFICATION.md` from that output.
Route geometry comes from `python3 _src/legs_extra.py` (all legs) or `python3 _src/legs_extra.py d5 d6a1` (selected legs, merged into `walklegs.json`).
`python3 _src/local_photos.py` refreshes the local photo copies. `_src/research/tools/render_levels.js` renders a built-in map level (`node render_levels.js out.png 127.700,26.280,127.800,26.440 8928 light`).
`_src/gplaces.py` looks up new stops on Google Maps (headless browser); `_src/newpics.py` adds freely licensed photos.
