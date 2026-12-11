# -*- coding: utf-8 -*-
# 12 Dec 2026: the Japanese name in brackets after the names of the guide's notes (one patch, kept for the record)
import ast, re, runpy, os
p='tourguide.py'; t=open(p,encoding='utf-8').read()
def rep(old,new):
    global t
    assert t.count(old)==1,(old[:60],t.count(old)); t=t.replace(old,new)
R=[
("A monument beside the ticket gates of Naha Airport Station says so.","A monument beside the ticket gates of Naha Airport Station（那覇空港駅） says so."),
("the Welcome Hall on the 2nd floor is an atrium facing the runway, with palm trees standing in it.","the Welcome Hall（ウェルカムホール） on the 2nd floor is an atrium facing the runway, with palm trees standing in it."),
("speed of its rebirth: Naha's Miracle Mile","speed of its rebirth: Naha's Miracle Mile（奇跡の１マイル）"),
("The Ernie Pyle International Theater stood near the middle of the street, where Tenbusu Naha is now.","The Ernie Pyle International Theater（アーニー・パイル国際劇場） stood near the middle of the street, where Tenbusu Naha（てんぶす那覇） is now."),
("About 1.6 km from the prefectural office to Asato, it was among","About 1.6 km from the prefectural office to Asato（安里）, it was among"),
("with an 'A sign'. Club 88 held one.","with an 'A sign'（Aサイン）. Club 88（CLUB 88） held one."),
("Club 88 became Steak House 88 in 1978.","Club 88 became Steak House 88（ステーキハウス88） in 1978."),
("s=\"Blue Seal was born inside a US base:","s=\"Blue Seal（ブルーシール） was born inside a US base:"),
("The move to Urasoe that year began","The move to Urasoe（浦添） that year began"),
("and it leads to his family's tomb","and it leads to his family's tomb（ royal mausoleum）"),
("The grooves in the slippery Ryukyu limestone were carved for a grip:","The grooves in the slippery Ryukyu limestone（琉球石灰岩） were carved for a grip:"),
("'Tamaudun (1501): one room held the dead,","'Tamaudun（玉陵）, built in 1501: one room held the dead,"),
("('Dragon pillars.', 'The pair in front stand about 3.1 m tall","('Dragon pillars（大龍柱）.', 'The pair in front stand about 3.1 m tall"),
("The king governed on the first floor and led rituals on the second; the third is an attic for ventilation.","The king governed on the first floor, Shichagui（下庫理）, and led rituals on the second, Ufgushiku（大庫理）; the third is an attic for ventilation."),
("s='Okinawa soba contains no buckwheat:","s='Okinawa soba（沖縄そば） contains no buckwheat:"),
("'Honba Okinawa Soba' was approved on 17 October 1978.","'Honba Okinawa Soba'（本場沖縄そば） was approved on 17 October 1978."),
("Flat noodles in the north of the island, medium curly ones around Naha.","Flat noodles in the north of the island, medium curly ones around Naha（那覇）."),
("s='A museum built like a castle, holding bones 18,000 years old","s='A museum built like a castle, a gusuku（グスク）, holding bones 18,000 years old"),
("('The Bridge of Nations bell.', ", "('The Bridge of Nations bell（万国津梁の鐘）.', "),
("('People of 18,000 years ago.', 'Two reconstructions of Minatogawa man, whose bones were found at Yaese,","('People of 18,000 years ago.', 'Two reconstructions of Minatogawa man（港川人）, whose bones were found at Yaese（八重瀬）,"),
("s=\"Naha's kitchen began as a black market after the war and became a city-run market in 1950.\"","s=\"The kitchen of Naha's people, the Makishi Public Market（牧志公設市場）, began as a black market after the war and became a city-run market in 1950.\""),
("('One giant: Jinta.', '","('One giant: Jinta（ジンタ）.', '"),
("s='The theatre takes its name from Okichan, a dolphin","s='The theatre takes its name from Okichan（オキちゃん）, a dolphin"),
("The top of the Aqua Room is an acrylic sheet","The top of the Aqua Room（アクアルーム） is an acrylic sheet"),
("s='A village behind a wall of trees: fukugi were planted around Okinawan houses as a break against typhoons, and Bise has kept","s='A village behind a wall of trees: fukugi（フクギ） were planted around Okinawan houses as a break against typhoons, and Bise（備瀬） has kept"),
("('A beach in a lagoon.', 'Emerald Beach, at the end of the lane,","('A beach in a lagoon.', 'Emerald Beach（エメラルドビーチ）, at the end of the lane,"),
("s='The sanshin is a three-stringed lute faced with python skin,","s='The sanshin（三線） is a three-stringed lute faced with python skin,"),
("('When the kachāshī starts.', \"Everyone stands","('When the kachāshī（カチャーシー） starts.', \"Everyone stands"),
("s=\"The castle-builder's own castle: Gosamaru, called a master of the craft,","s=\"The castle-builder's own castle: Gosamaru（護佐丸）, called a master of the craft,"),
("s=\"'Yachimun' is the Okinawan word for pottery. The potters came here from Naha in 1972,","s=\"'Yachimun'（やちむん） is the Okinawan word for pottery. The potters came here from Naha（那覇） in 1972,"),
("('The big kiln.', 'The Kita-gama of 1992 has thirteen chambers;","('The big kiln.', 'The Kita-gama（北窯） of 1992 has thirteen chambers;"),
("('Shisa in pairs.', '","('Shisa（シーサー） in pairs.', '"),
("s='American Village stands on land that was sea","s='American Village（アメリカンビレッジ） stands on land that was sea"),
("('No more Ferris wheel.', 'The wheel that marked","('No more Ferris wheel（観覧車）.', 'The wheel that marked"),
("s='Depot Island stands where a government rest home","s='Depot Island（デポアイランド） stands where a government rest home"),
("Christmas Land, on the 2nd floor, keeps more","Christmas Land（クリスマスランド）, on the 2nd floor, keeps more"),
("('A Christmas pyramid.', 'An 18 m Christmas pyramid stands","('A Christmas pyramid（クリスマスピラミッド）.', 'An 18 m Christmas pyramid stands"),
("s='Akamine is the southernmost railway station in Japan.'","s='Akamine（赤嶺） is the southernmost railway station in Japan.'"),
("in Greek-style buildings, with shisa to greet you.\"","in Greek-style buildings, with shisa（シーサー） to greet you.\""),
("('A garden for playing.', \"'Ashibinaa' means","('A garden for playing.', \"'Ashibinaa'（あしびなー） means"),
("s='An island that was a US Navy ammunition store until 1977; the terrace opened on its slope in 2015.'","s='Senaga-jima（瀬長島） was a US Navy ammunition store until 1977; the terrace opened on its slope in 2015.'"),
("('Sea wind.', \"'Umikaji' means sea wind in Okinawan.\", 'N4:F3', 'x')","('Sea wind.', \"'Umikaji'（ウミカジ） means sea wind in Okinawan.\", 'N4:F3', 'x')"),
("by order of King Shō Hashi, to entertain envoys from China.","by order of King Shō Hashi（尚巴志王）, to entertain envoys from China."),
("(\"Shaped like a dragon's head.\", 'It was also called","(\"Shaped like a dragon's head（龍潭）.\", 'It was also called"),
("s=\"'Pork' in Okinawa means luncheon meat:","s=\"'Pork'（ポーク） in Okinawa means luncheon meat:"),
("('Pork tamago.', '","('Pork tamago（ポークたまご）.', '"),
("s='The cave took about 300,000 years to form:","s='The cave, Gyokusendo（玉泉洞）, took about 300,000 years to form:"),
("('Eisa.', \"A prayer dance","('Eisa（エイサー）.', \"A prayer dance"),
("('A toilet that fed pigs.', 'The fūru in the old village","('A toilet that fed pigs.', 'The fūru（フール） in the old village"),
("s='The last battle fought on Japanese soil ended on this hill on 23 June 1945,","s='The last battle fought on Japanese soil ended on this hill, Mabuni（摩文仁）, on 23 June 1945,"),
("('Names, all of them.', 'The Cornerstone of Peace lists","('Names, all of them.', 'The Cornerstone of Peace（平和の礎） lists"),
("merged as 'Himeyuri'.","merged as 'Himeyuri'（姫百合）."),
("Villagers built the first in April 1946; the present one dates from 1957.","Villagers built the first Himeyuri tower（ひめゆりの塔） in April 1946; the present one dates from 1957."),
("s='The largest villa of the Ryukyu kings, finished in 1799 under King Shō On:","s='Shikinaen（識名園）, the largest villa of the Ryukyu kings, finished in 1799 under King Shō On（尚温王）:"),
("so that majimun, spirits that can only go straight, cannot follow.","so that majimun（マジムン）, spirits that can only go straight, cannot follow."),
("It served as the guest house for Chinese envoys;","It served as the guest house for the envoys of China（冊封使）;"),
("Jōyachi is glazed and fired at about 1,200 °C; arayachi is unglazed, for the big jars.","Jōyachi（上焼き） is glazed and fired at about 1,200 °C; arayachi（荒焼き） is unglazed, for the big jars."),
("\"A great Tsuboya-ware 'ufu shisa' stands at a corner of the street.\"","\"A great Tsuboya-ware 'ufu shisa'（うふシーサー） stands at a corner of the street.\""),
("s='A shrine that comes first among the eight of the old kingdom, and a garden built with materials from a Chinese city.'","s='Naminoue（波上宮） comes first among the eight shrines of the old kingdom; Fukushuen（福州園） is a garden built with materials from a Chinese city.'"),
("'The garden of 1992 marks ten years of friendship with Fuzhou, in the quarter","'The garden of 1992 marks ten years of friendship with Fuzhou（福州）, in the quarter"),
("'Naminoue led the Ryukyu Eight Shrines; the king came in person every New Year.","'Naminoue led the Ryukyu Eight Shrines（琉球八社）; the king came in person every New Year."),
("('The observation deck.', 'On the 4th floor","('The observation deck（見学者デッキ）.', 'On the 4th floor"),
("The check-in hall is named for the fukugi, the windbreak tree of Okinawa, said to bring happiness.","The check-in hall is named for the fukugi（フクギ）, the windbreak tree of Okinawa, said to bring happiness."),
]
for old,new in R:
    if '（ royal mausoleum）' in new: new=new.replace("（ royal mausoleum）","（玉陵）")
    rep(old,new)
ast.parse(t); open(p,'w',encoding='utf-8').write(t)
T=runpy.run_path(p)['TOUR']
names=set()
for k,v in T.items():
    for txt in [v['s']]+[b[0]+' '+b[1] for b in v['l']]:
        for m in re.findall(r'（([^）]*[\u3040-\u30ff\u4e00-\u9fff][^）]*)）',txt): names.add(m)
corpus=''.join(open('research/verify/'+f,encoding='utf-8').read() for f in os.listdir('research/verify') if f.endswith('.md'))
print('Japanese names in the notes:',len(names),'| not in the research corpus:',sorted(n for n in names if n not in corpus))
