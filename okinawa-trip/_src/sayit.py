#!/usr/bin/env python3
"""How to say what is written in Japanese on the cards of the rides (asked for on 12 Dec 2026): the destination sign and the name on the badge.
Latin letters only, spelled as the phrasebook spells them (a double vowel is held a little longer). Empty where the English on the card already is the name.
Read by itinerary.py, which adds both to every ride, and by verify.py, which refuses a ride whose destination is missing here."""
SAY = {   # how to say the destination sign, in Latin letters as the phrasebook spells them: for the driver, the information desk or a passer-by
    '運天港': 'Unten-koo', '那覇空港': 'Naha Kuukoo', '首里': 'Shuri', 'てだこ浦西': 'Tedako Uranishi', '読谷バスターミナル': 'Yomitan Basu Taaminaru',
    '那覇バスターミナル': 'Naha Basu Taaminaru', '琉球ホテル＆リゾート名城ビーチ': 'Ryuukyuu Hoteru ando Rizooto Nashiro Biichi',
    '国際通り入口': 'Kokusai-doori Iriguchi', '玉泉洞前': 'Gyokusendoo-mae', '玉泉洞前（東風平経由）': 'Gyokusendoo-mae, Kochinda keiyu',
    '平和祈念堂入口': 'Heiwa Kinen-doo Iriguchi', 'ひめゆりの塔前': 'Himeyuri no Too-mae', '糸満バスターミナル': 'Itoman Basu Taaminaru',
    '新川営業所': 'Arakawa Eigyoosho', '三重城': 'Mie-gusuku', 'アウトレットモールあしびなー': 'Autoretto Mooru Ashibinaa',
    '瀬長島ホテル ウミカジテラス': 'Senagajima Hoteru Umikaji Terasu'}
NSAY = {'ゆいレール': 'yui reeru', 'やんばる急行バス': 'yanbaru kyuukoo basu'}          # how to say the name on the badge of a ride card
STOPSAY = {   # how to say a stop where you board or get off, where the English on the card is a translation and not the spelling
    '美浜アメリカンビレッジ入口': 'Mihama Amerikan Birejji Iriguchi', 'アウトレットモールあしびなー': 'Autoretto Mooru Ashibinaa',
    '瀬長島ホテル ウミカジテラス': 'Senagajima Hoteru Umikaji Terasu', '瀬長島ホテル': 'Senagajima Hoteru'}
