#!/usr/bin/env python3
"""What a guide would point out at each stop: the "guide's notes" on every card of the pages, in the voice of a tour guide.

Key of an entry: the step, as in the phrasebook: d<day><plan a|b><index>.  The entry:
  n     short name for lists
  s     what the guide says on arrival: one or two sentences
  ss    the rows of the research reports that the facts of s come from
  l     what to look for: (lead, text, rows) per point; a fourth element 'x' marks a point of the saved pages and files only
Rows are written 'N0:O2' (file N0_zakimi.md, row O2) or 'C1' (the report of letter C, row C1).  verify.py checks that every row named
here exists in _src/research/verify with a confirmed quote (and, for the reports N*, that the quote was found on its page by
quotecheck.py), and that the pages carry the notes; the text itself is written here.
Nothing here repeats times, prices or directions: those stay in the description and the tip of the step."""

# the steps that get no notes on purpose: rides, bus stops, check-in and check-out, homecoming, and the street whose notes stand on the card of the apartment
NO_NOTES = {'d1a1', 'd2a0', 'd2a4', 'd3a0', 'd3a1', 'd3a6', 'd4a0', 'd4a1', 'd4a2', 'd4a4', 'd4a6', 'd4a11', 'd4a12',
            'd5a1', 'd5a5', 'd5a6', 'd5a8', 'd6a0', 'd6a3', 'd6a5'}          # since 12 Dec 2026: step 6 of day 5 is the monorail to Akamine, step 8 the way home


def tour_html(t, chat=False):
    """The notes as they stand on a card (the same markup on the three pages)."""
    return '<div class="tg"><p class="tg-s">%s</p><ul>%s</ul></div>' % (
        esc(t['s']), ''.join('<li><b>%s</b> %s</li>' % (esc(b[0]), esc(b[1])) for b in points(t, chat)))


def points(t, chat=False):
    """The points to look for, without those of the saved pages only when this is the chat page."""
    return [b for b in t['l'] if not (chat and len(b) > 3 and b[3] == 'x')]


esc = lambda x: str(x).replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')      # noqa: E731  text of a card, never an attribute

TOUR = {
    # ---------------------------------------------------------------- Sat 12 Dec 2026: arrival
    'd1a0': dict(
        n='Naha Airport',
        s="Okinawa's railway starts at this airport, and its first station is the westernmost in Japan.",
        ss='N1:M1 N1:M2',
        l=[('The westernmost station.', 'A monument beside the ticket gates of Naha Airport Station（那覇空港駅） says so.', 'N1:M2'),
           ('Palms indoors.', 'Where you catch the train, the Welcome Hall（ウェルカムホール） on the 2nd floor is an atrium facing the runway, with palm trees standing in it.', 'N6:E5 N6:E9')]),
    'd1a2': dict(
        n='Kokusai-dori, your street',
        s="Your street took its name from a cinema and its nickname from the speed of its rebirth: Naha's Miracle Mile（奇跡の１マイル）.",
        ss='N1:K1 N1:K2',
        l=[('Named after a cinema.', 'The Ernie Pyle International Theater（アーニーパイル国際劇場） stood near the middle of the street, where Tenbusu Naha（てんぶす那覇） is now.', 'N1:K1'),
           ('A mile that rose first.', 'About 1.6 km from the prefectural office to Asato（安里）, it was among the first places in the prefecture to recover after the war.', 'N1:K2 N1:K3'),
           ('Where Naha shops.', 'Step into the lanes just south, 市場本通り and 平和通り above all: that is where local people shop.', 'N1:K4')]),
    'd1a3': dict(
        n='Steak House 88',
        s='A steak supper is an Okinawan habit with a paper trail: this chain began in 1955 as a place Americans were allowed to enter.',
        ss='N1:S1 N1:S3',
        l=[('The A sign.', "Under US rule the military licensed restaurants for Americans and service members with an 'A sign'（Aサイン）. Club 88（CLUB 88） held one.", 'N1:S1'),
           ('Steak since 1978.', 'Club 88 became Steak House 88（ステーキハウス88） in 1978.', 'N1:S2')]),
    'd1a4': dict(
        n='Blue Seal ice cream',
        s="Blue Seal（ブルーシール） was born inside a US base: an American firm's dairy plant of 1948 made ice cream that only people on the base could get.",
        ss='N1:B1 N1:B5 N1:B2',
        l=[('Out in 1963.', "The move to Urasoe（浦添） that year began Okinawa's own ice-cream brand.", 'N1:B3'),
           ('An American title.', "The name is the 'Blue Seal' given to dairy products that won America's Blue Ribbon award.", 'N1:B4')]),
    # ---------------------------------------------------------------- Sun 13 Dec 2026: Shuri and Naha
    'd2a1': dict(
        n='Kinjo stone road and Tamaudun',
        s="A king's road: the lane is a piece of the highway to the south that King Shō Shin began in 1522, and it leads to his family's tomb（玉陵）.",
        ss='N2:A1 N2:B1',
        l=[('Grooves cut on purpose.', 'The grooves in the slippery Ryukyu limestone（琉球石灰岩） were carved for a grip: they were not worn by feet.', 'N2:A5'),
           ('Three stone rooms.', 'Tamaudun（玉陵）, built in 1501: one room held the dead, one the bones after the washing rite, one the kings and queens.', 'N2:B1 N2:B2'),
           ('Coral sand, stone lions.', 'The courts are spread with coral sand for purification; two stone lions of a hard Chinese stone keep watch.', 'N2:B7 N2:B4'),
           ('First National Treasure.', 'In 2018 Tamaudun became the first building in Okinawa to be named a National Treasure.', 'N2:B6', 'x')]),
    'd2a2': dict(
        n='The rebuilt main hall',
        s='Three weeks old and five centuries old: the hall of the Ryukyu kings for about 450 years, burned in 1453, 1660, 1709, 1945 and 2019, and standing again.',
        ss='N2:C6 N2:C2 N2:C1',
        l=[('Three floors, two thrones.', 'The king governed on the first floor, Shichagui（下庫理）, and led rituals on the second, Ufgushiku（大庫理）; the third is an attic for ventilation.', 'N2:C3'),
           ('Red of Okinawa.', 'The walls are painted with a pigment made from iron bacteria found in the prefecture.', 'N2:C12'),
           ('Dragon pillars（大龍柱）.', 'The pair in front stand about 3.1 m tall and weigh about 1.4 tonnes each.', 'N2:C4'),
           ('Dragons of clay.', 'The dragon heads on the roof ridge are ceramic, about 3 m, fired in nearly 200 pieces.', 'N2:C13', 'x'),
           ('Fifteen minutes inside.', 'Shoes come off, and the viewing of the interior takes about a quarter of an hour.', 'N2:C8 N2:C9', 'x')]),
    'd2a3': dict(
        n='Okinawa soba',
        s='Okinawa soba（沖縄そば） contains no buckwheat: wheat noodles in a broth of pork and bonito, under a name the island had to win.',
        ss='N2:D1 N2:D2',
        l=[('A name won in 1978.', "In 1976 the trade watchdog forbade the word soba for it; 'Honba Okinawa Soba'（本場沖縄そば） was approved on 17 October 1978.", 'N2:D2'),
           ('Thicker as you go north.', 'Flat noodles in the north of the island, medium curly ones around Naha（那覇）.', 'N2:D3'),
           ('What goes on top.', 'Braised pork belly, fish cake, spring onion and red ginger.', 'N2:D1', 'x')]),
    'd2a5': dict(
        n='Prefectural Museum',
        s='A museum built like a castle, a gusuku（グスク）, holding bones 18,000 years old and the bell that rang for a kingdom.',
        ss='N2:F2 N2:F4 N2:F3',
        l=[('The Bridge of Nations bell（万国津梁の鐘）.', "Cast in 1458 for the king's hall, it stands in the permanent galleries, its war scars in view; it sounds every half hour.", 'N2:F4'),
           ('People of 18,000 years ago.', 'Two reconstructions of Minatogawa man（港川人）, whose bones were found at Yaese（八重瀬）, stand in the galleries.', 'N2:F6 N2:F3'),
           ('Born after the battle.', 'Its forerunner opened in 1946, the year after the war ended here.', 'N2:F5'),
           ('A house outdoors.', 'A traditional house, a real storehouse and an old kiln stand outside.', 'N2:F10', 'x')]),
    'd2a6': dict(
        n='Makishi Public Market',
        s="The kitchen of Naha's people, the Makishi Public Market（牧志公設市場）, began as a black market after the war and became a city-run market in 1950.",
        ss='N2:G1 N2:G4',
        l=[('Carry it upstairs.', 'Since 1990 the fish bought below is cooked in the restaurants above, an idea taken from eating halls in Singapore.', 'N2:G3'),
           ('Seventy-five stalls.', 'Meat, fish and vegetables on the 1st floor; the present building opened in March 2023.', 'N2:G5 N2:G2'),
           ("Why 'First'.", 'It took the name when a second Makishi market opened, in 1969.', 'N2:G6', 'x')]),
    # ---------------------------------------------------------------- Mon 14 Dec 2026: the aquarium
    'd3a2': dict(
        n='Churaumi Aquarium',
        s='You enter on the fourth floor and walk down to the deep sea as if diving: about 10,000 tonnes of water, drawn from 300 m offshore.',
        ss='N3:A11 N3:A20 N3:A7',
        l=[("The world's first.", 'First aquarium to keep whale sharks, since 1995, and the first to breed manta rays in captivity, in 2007.', 'N3:A14 N3:A4 N3:A5'),
           ('One giant: Jinta（ジンタ）.', 'About 8.8 m and 6 tonnes. He came in 1995 at 4.6 m and is the longest-kept whale shark anywhere.', 'N3:A10 N3:A23 N3:A18'),
           ('A record-breaking window.', 'The panel is 22.5 m by 8.2 m and 60 cm thick, the largest in the world when the aquarium opened in 2002.', 'N3:A2 N3:A12 N3:A3'),
           ('Coral under the sky.', 'The coral tank has no roof: about 400 colonies, some growing for more than 20 years.', 'N3:A17', 'x'),
           ('Eighty-three tanks.', 'The big one holds 7,500 m³; the aquarium shows the sea from the surface to about 700 m down.', 'N3:A20 N3:A22', 'x')]),
    'd3a3': dict(
        n='Okichan Theater and the turtle pools',
        s='The theatre takes its name from Okichan（オキちゃん）, a dolphin who lived here from the 1975 Expo until December 2025.',
        ss='N3:B1 N3:B5 N3:A8',
        l=[('A dolphin of 52 years.', 'Okichan was a female bottlenose dolphin, estimated 52; younger dolphins perform now.', 'N3:B1 N3:B5'),
           ('Five of eight.', "The pool keeps five of the world's eight species of sea turtle; watch them underwater from the basement room.", 'N3:C1 N3:C10'),
           ('Mermaids.', "The manatees, said to be the animals behind mermaid tales, are four; two were born here, Japan's only manatee births.", 'N3:C2 N3:C9', 'x')]),
    'd3a4': dict(
        n='The Kuroshio Sea tank at feeding time',
        s='For the feeding, stand at the great panel, or go down to the Aqua Room and look up through its ceiling.',
        ss='N3:A21',
        l=[('A ceiling of water.', 'The top of the Aqua Room（アクアルーム） is an acrylic sheet: the whale shark and the mantas pass over your head.', 'N3:A21'),
           ('A manta born here.', 'A manta ray born in the tank in 2008 grew up there, adult in about five years: a first in captivity.', 'N3:A16'),
           ('Fresh seawater.', 'Up to 3,000 m³ an hour is pumped in from 300 m offshore.', 'N3:A7', 'x'),
           ('Seats with a view.', 'About 80 species swim in the tank, and 56 seats face the panel.', 'N3:A1', 'x')]),
    'd3a5': dict(
        n='Bise fukugi tree road',
        s='A village behind a wall of trees: fukugi（フクギ） were planted around Okinawan houses as a break against typhoons, and Bise（備瀬） has kept its rows for 250 years or more.',
        ss='N3:D7 N3:D1',
        l=[('Three hundred years.', 'The oldest of the trees are said to be about 300 years old.', 'N3:D6'),
           ('A beach in a lagoon.', 'Emerald Beach（エメラルドビーチ）, at the end of the lane, lies inside a coral lagoon, which is rare in Okinawa.', 'N3:D5'),
           ('Bark for yellow.', 'Fukugi bark dyed kimono yellow; the trees stand straight against the sea wind.', 'N3:D7', 'x')]),
    'd3a7': dict(
        n="Sanshin and min'yō",
        s='The sanshin（三線） is a three-stringed lute faced with python skin, brought from China in the Ryukyu period and played at the royal court.',
        ss='N3:E4 N3:E1 N3:E5',
        l=[('When the kachāshī（カチャーシー） starts.', "Everyone stands and raises both hands, 'stirring the sky': open hands for women, fists for men.", 'N3:E6 N3:E8'),
           ('The word.', 'Kachāshī comes from a word for stirring and mixing.', 'N3:E6')]),
    # ---------------------------------------------------------------- Tue 15 Dec 2026: Yomitan and American Village
    'd4a3': dict(
        n='Zakimi Castle',
        s="The castle-builder's own castle: Gosamaru（護佐丸）, called a master of the craft, raised it as his stronghold around 1420, and its masonry is said to be the finest in Okinawa.",
        ss='N0:V1 N0:O1 N0:O7',
        l=[('Waves, not lines.', 'The front wall juts out in waves, so defenders saw below without leaning out.', 'N0:O2 N0:O9'),
           ('The wedge in the gate.', "Okinawa's oldest arch gate, with a wedge set into its middle to strengthen it: found in no other castle.", 'N0:O4'),
           ("Gosamaru's end.", 'Legend: in 1458 the rival he was set to watch called him a traitor, and he took his own life rather than fight his king.', 'N0:G1 N0:G2 N0:G4'),
           ('On top of the wall.', 'Room for five or six adults. On a clear day, look south to Naha and Shuri, where you were on Sunday.', 'N0:O5 N0:O6', 'x'),
           ('A path that tricks.', 'One passage seems to lead deeper into the castle and stops dead: a trap for attackers.', 'N0:O3', 'x'),
           ('A dam in miniature.', 'The curves work like the arch of a dam: they hold on soft ground, and each bend was a lookout.', 'N0:T1', 'x')]),
    'd4a5': dict(
        n='Yachimun no Sato',
        s="'Yachimun'（やちむん） is the Okinawan word for pottery. The potters came here from Naha（那覇） in 1972, when a growing city no longer allowed their kiln smoke.",
        ss='N4:A1 N4:A2 N4:A3a',
        l=[('The big kiln.', 'The Kita-gama（北窯） of 1992 has thirteen chambers; pine burns for four days while four potters take turns.', 'N4:A3c N4:A7 N4:A3d'),
           ('Shisa（シーサー） in pairs.', 'One mouth is open to drive evil away, the other shut to keep good fortune in: so the saying goes.', 'N4:A5b'),
           ('A kiln of red tiles.', 'The 1980 kiln has nine chambers and was built of old roof tiles, utility poles and Ryukyu limestone.', 'N4:A3b', 'x'),
           ('On old military land.', 'The first kiln stands where a US disposal ground for unexploded shells used to be.', 'N4:A6', 'x')]),
    'd4a7': dict(
        n='American Village',
        s='American Village（アメリカンビレッジ） stands on land that was sea until the 1980s, reclaimed beside an airfield the US returned in 1981.',
        ss='N4:B1 N4:B1b',
        l=[('No more Ferris wheel（観覧車）.', 'The wheel that marked the fairground here was taken down in 2022; a hotel opened on its site in 2026.', 'N4:B4b N4:B4'),
           ('Built since 1997.', 'Work began that year; the first centre opened in 1998 and the village took its present shape around 2004.', 'N4:B2'),
           ('Nearly 200 shops.', 'The village has close to 200 shops and restaurants.', 'N4:B3', 'x')]),
    'd4a8': dict(
        n='Depot Island',
        s='Depot Island（デポアイランド） stands where a government rest home stood until 2008; its shops opened in July 2010.',
        ss='N4:C1b N4:C1',
        l=[('Floating on the waves.', 'The concrete wave-breakers are painted blue, so that from the sea the town seems to float.', 'N4:C5'),
           ('Lifted to see the sea.', 'The whole site was raised by 2.8 m and sloped towards the water.', 'N4:C4'),
           ('No utility poles.', 'There is not one on the island.', 'N4:C4', 'x')]),
    'd4a9': dict(
        n='The Seaside building',
        s='Christmas all year round, at the seaward end of the island.',
        ss='N4:D1',
        l=[('A thousand decorations.', 'Christmas Land（クリスマスランド）, on the 2nd floor, keeps more than 1,000 Christmas goods in stock all year.', 'N4:D1'),
           ('Bright and weathered.', "The island's buildings are painted pink, orange and other bright colours, and left to age.", 'N4:C2a')]),
    'd4a10': dict(
        n='Sunset Beach',
        s='The beach faces due west, and the winter lights run from the village all the way to the sand.',
        ss='N4:B5c N4:B5a',
        l=[('A Christmas pyramid（クリスマスピラミッド）.', 'An 18 m Christmas pyramid stands in the village this winter, until February 2027.', 'N4:B7'),
           ('The lights have a name.', 'The Mihama American Village Illumination lights the street from the tourism office to this beach.', 'N4:B5a N4:B5c')]),
    'd4b0': dict(
        n='Akamine',
        s='Akamine（赤嶺） is the southernmost railway station in Japan.',
        ss='N1:M3',
        l=[('The monument.', 'One in the square in front of the station says so.', 'N1:M3'),
           ('A young line.', "Okinawa's monorail opened on 10 August 2003.", 'N1:M1')]),
    'd4b1': dict(
        n='Ashibinaa outlet mall',
        s="Okinawa's only outlet mall, opened in December 2002 in Greek-style buildings, with shisa（シーサー） to greet you.",
        ss='N4:E1 N4:E2 N4:E5',
        l=[('A garden for playing.', "'Ashibinaa'（あしびなー） means a playground where old and young gathered, said to have existed in every village.", 'N4:E3'),
           ("Japan's southernmost.", "The mall calls itself the country's southernmost outlet.", 'N4:E5')]),
    'd4b2': dict(
        n='Umikaji Terrace',
        s='Senaga-jima（瀬長島） was a US Navy ammunition store until 1977; the terrace opened on its slope in 2015.',
        ss='N4:F2 N4:F1',
        l=[('Under the planes.', 'The island lies on the flight paths: planes cross slowly overhead on their way down to the airport.', 'N4:F5'),
           ('Left by the Navy.', 'Stone pillars about 50 cm high line the road; walls of the old magazine remain near the top.', 'N4:F7'),
           ('Sea wind.', "'Umikaji'（ウミカジ） means sea wind in Okinawan.", 'N4:F3', 'x')]),
    'd4b4': dict(
        n='Ryutan pond',
        s='The pond below the castle was dug in 1427 by order of King Shō Hashi（尚巴志王）, to entertain envoys from China.',
        ss='N4:G1',
        l=[("Shaped like a dragon's head（龍潭）.", 'It was also called the fish pond for the many fish in it.', 'N4:G4'),
           ('The oldest inscription.', "A stone record of its making, Okinawa's oldest inscription, once stood nearby.", 'N4:G5')]),
    # ---------------------------------------------------------------- Wed 16 Dec 2026: the south
    'd5a0': dict(
        n='Potama',
        s="'Pork'（ポーク） in Okinawa means luncheon meat: it came in cans under US rule after the war and became everyday cooking.",
        ss='N5:A1 N5:A2',
        l=[('Pork tamago（ポークたまご）.', 'Luncheon meat and egg in a rice ball: an Okinawan soul food sold in every convenience store.', 'N5:A2 N5:A1'),
           ('Made after you order.', "Each ball is shaped when you ask for it, from the shop's own luncheon meat: 37 balls to a loaf.", 'N5:A4')]),
    'd5a2': dict(
        n='Okinawa World and Gyokusendo cave',
        s='The cave, Gyokusendo（玉泉洞）, took about 300,000 years to form: 5 km of passages with more than a million stalactites; 890 m of them can be walked.',
        ss='N5:B2 N5:B5',
        l=[('Eisa（エイサー）.', "A prayer dance to send the ancestors' spirits home, led by a drum weighing 5 to 8 kg.", 'N5:B6 N5:B9'),
           ('Glass from bottles.', 'Okinawan glass began after the war by reusing the Coca-Cola bottles Americans brought.', 'N5:B12'),
           ('A toilet that fed pigs.', 'The fūru（フール） in the old village was privy and pigsty in one.', 'N5:B17'),
           ('Houses with scars.', 'Four houses over 100 years old were moved here; one keeps shell scars from the battle.', 'N5:B7 N5:B10 N5:B16', 'x'),
           ('A paid sight since 1972.', "It opened on 28 April 1972 as the prefecture's first paid attraction.", 'N5:B15', 'x')]),
    'd5a3': dict(
        n='Peace Memorial Park',
        s='The last battle fought on Japanese soil ended on this hill, Mabuni（摩文仁）, on 23 June 1945, and about 200,000 people died in it.',
        ss='N5:C1 N5:C2 N5:C3',
        l=[('Names, all of them.', 'The Cornerstone of Peace（平和の礎） lists 242,659 names, whatever their nationality, soldier or civilian.', 'N5:C4 N5:C10 N5:C11'),
           ('One in four.', "About a quarter of the prefecture's people died; some 94,000 of the dead were Okinawan residents.", 'N5:C9 N5:C3'),
           ('Ordered like the island.', 'Okinawan names run from the plaza in geographic order: north, centre, Naha, south, then the remote islands.', 'N5:C5'),
           ('A flame from three fires.', 'The Flame of Peace joins fire from Hiroshima, Nagasaki and the island of Akajima, where US forces first landed.', 'N5:C14', 'x')]),
    'd5a4': dict(
        n='Himeyuri Peace Museum',
        s='On 23 March 1945, 222 schoolgirls and 18 of their teachers were sent to nurse soldiers in the army hospital. 136 of them never came home.',
        ss='N5:D1 N5:D2',
        l=[('Lily.', "The name comes from the two schools' magazines, merged as 'Himeyuri'（姫百合）.", 'N5:D3'),
           ('After 18 June 1945.', 'The hospital was dissolved that day; within a few days more than a hundred of them were dead.', 'N5:D8'),
           ('A tower raised twice.', 'Villagers built the first Himeyuri tower（ひめゆりの塔） in April 1946; the present one dates from 1957.', 'N5:D5'),
           ('227 in all.', 'Students and teachers sent elsewhere died too: 227 names are on the cenotaph.', 'N5:D2', 'x')]),
    # ---------------------------------------------------------------- Thu 17 Dec 2026: Naha, and the flight home
    'd6a1': dict(
        n='Shikinaen Garden',
        s='Shikinaen（識名園）, the largest villa of the Ryukyu kings, finished in 1799 under King Shō On（尚温王）: a garden made to be strolled around its pond.',
        ss='N6:A2 N6:A1 N6:A3',
        l=[('A pond like a heart.', "The pond copies the cursive character for 'heart', with two islands and a hexagonal Chinese gazebo on the water.", 'N6:A3 N6:A12'),
           ('A path to fool spirits.', 'The stone path bends in an S so that majimun（マジムン）, spirits that can only go straight, cannot follow.', 'N6:A13'),
           ('Guests from China.', "It served as the guest house for the envoys of China（冊封使）; the last king's mission came in 1866.", 'N6:A4 N6:A10'),
           ('Twenty years of repair.', 'Damaged in the war, it was restored from 1975 to 1996.', 'N6:A5', 'x')]),
    'd6a2': dict(
        n='Tsuboya pottery street',
        s='In 1682 the royal government gathered the potters of three kiln districts into this one street; about twenty potteries still work here.',
        ss='N6:B1 N6:B8',
        l=[('Two kinds of ware.', 'Jōyachi（上焼き） is glazed and fired at about 1,200 °C; arayachi（荒焼き） is unglazed, for the big jars.', 'N6:B5'),
           ('A giant shisa.', "A great Tsuboya-ware 'ufu shisa'（うふシーサー） stands at a corner of the street.", 'N6:B10'),
           ('The old climbing kiln.', '南ヌ窯 is the only kiln left on the street, and it is no longer fired.', 'N6:B2', 'x'),
           ("A potter's house.", '新垣家住宅 made pottery until 1974; an Important Cultural Property since 2002.', 'N6:B3', 'x')]),
    'd6a4': dict(
        n='Naminoue Shrine and Fukushuen',
        s='Naminoue（波上宮） comes first among the eight shrines of the old kingdom; Fukushuen（福州園） is a garden built with materials from a Chinese city.',
        ss='N6:C2 N6:D2',
        l=[('First of eight.', 'Naminoue led the Ryukyu Eight Shrines（琉球八社）; the king came in person every New Year.', 'N6:C2 N6:C7'),
           ('Fuzhou in Naha.', 'The garden of 1992 marks ten years of friendship with Fuzhou（福州）, in the quarter where settlers from Fujian lived from 1392.', 'N6:D1 N6:D5 N6:D9'),
           ('Twin towers.', "A pair of granite towers, small copies of Fuzhou's twin pagodas, rise by the pond.", 'N6:D3'),
           ('Above the waves.', 'People prayed on this cliff edge to the gods of the sea beyond, long before there was a shrine.', 'N6:C5', 'x')]),
    'd6a6': dict(
        n='Naha Airport',
        s='Two free things at the airport: a deck with a view and a hall named for a tree.',
        ss='N6:E3 N6:E8',
        l=[('The observation deck（見学者デッキ）.', 'On the 4th floor of the international area, open 8:00–19:00.', 'N6:E3'),
           ('Fukugi Hall（ふくぎホール）.', 'The check-in hall is named for the fukugi（フクギ）, the windbreak tree of Okinawa, said to bring happiness.', 'N6:E8 N6:E10'),
           ('The newest terminal.', 'The international building dates from 2014.', 'N6:E1', 'x')]),
}

# 12 Dec 2026: the sunset at the terrace moved from the dropped second plan of Tuesday (d4b2) to Wednesday evening (step 7); same place, same notes.
TOUR['d5a7'] = TOUR['d4b2']
TOUR_DROPPED = {k: TOUR.pop(k) for k in ('d4b0', 'd4b1', 'd4b2', 'd4b4')}     # the notes of the dropped second plan of Tuesday (the outlet mall, the terrace, the lanterns), kept for the record
