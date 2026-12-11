#!/usr/bin/env python3
"""Phrasebook for the traveller: Japanese to say, or to show on the phone to staff.
Data (GROUPS) plus the one piece of page code (CSS, overlay, JS) shared by the picture guide and the two map pages.
A phrase = Japanese as normally written (ja), how to say it in the alphabet (romaji), the English meaning (en).
Every page shows a step's phrases collapsed by default; one tap opens a phrase full screen in large type to show to staff."""
import html as _h
import json


def P(ja, romaji, en):
    return dict(ja=ja, romaji=romaji, en=en)


GROUPS = [
    ('basic', 'Basics', 'あいさつ・基本', [
        P('こんにちは。', 'Konnichiwa.', 'Hello.'),
        P('すみません。', 'Sumimasen.', 'Excuse me (to get attention, or to say sorry).'),
        P('お願いします。', 'Onegai shimasu.', 'Please.'),
        P('ありがとうございます。', 'Arigatoo gozaimasu.', 'Thank you.'),
        P('英語を話せる方はいますか？', 'Eigo o hanaseru kata wa imasu ka?', 'Is there anyone who speaks English?'),
        P('日本語が少ししか話せません。', 'Nihongo ga sukoshi shika hanasemasen.', 'I only speak a little Japanese.'),
        P('ゆっくり話してもらえますか？', 'Yukkuri hanashite moraemasu ka?', 'Could you speak slowly?'),
        P('書いてもらえますか？', 'Kaite moraemasu ka?', 'Could you write it down for me?'),
        P('いくらですか？', 'Ikura desu ka?', 'How much is it?'),
        P('カードは使えますか？', 'Kaado wa tsukaemasu ka?', 'Can I pay by card?'),
        P('トイレはどこですか？', 'Toire wa doko desu ka?', 'Where is the toilet?'),
        P('現金で払います。', 'Genkin de haraimasu.', 'I’ll pay in cash.'),
        P('大丈夫です。ありがとう。', 'Daijoobu desu. Arigatoo.', 'No thank you, I’m fine.'),
    ]),
    ('bus', 'Bus', 'バス', [
        P('どこで降りればいいですか？', 'Doko de orireba ii desu ka?', 'Where should I get off?'),
        P('このバス停で合っていますか？', 'Kono basutei de atte imasu ka?', 'Is this the right bus stop?'),
        P('次のバスは何時ですか？', 'Tsugi no basu wa nanji desu ka?', 'When is the next bus?'),
        P('料金はいくらですか？', 'Ryookin wa ikura desu ka?', 'How much is the fare?'),
        P('カードで払えますか？', 'Kaado de haraemasu ka?', 'Can I pay by card?'),
        P('荷物を置いてもいいですか？', 'Nimotsu o oitemo ii desu ka?', 'May I put my luggage in the luggage space?'),
    ]),
    ('taxi', 'Taxi', 'タクシー', [
        P('那覇市牧志2丁目7-2-2 コンドミニオ マキシ アネッソ（牧志駅の近く）', 'Naha-shi Makishi ni-choome 7-2-2, Condominio Makishi Annesso (Makishi-eki no chikaku)', 'The apartment, in Japanese: show this to the driver.'),
        P('那覇空港の国際線ターミナルまでお願いします。', 'Naha Kuukoo no kokusaisen Taaminaru made onegai shimasu.', 'To the international terminal at Naha Airport, please.'),
        P('ここで止めてください。', 'Koko de tomete kudasai.', 'Please stop here.'),
        P('いくらくらいかかりますか？', 'Ikura kurai kakarimasu ka?', 'About how much will it be?'),
        P('カードは使えますか？', 'Kaado wa tsukaemasu ka?', 'Do you take cards?'),
    ]),
    ('restaurant', 'Restaurant', '食堂・レストラン', [
        P('一人です。', 'Hitori desu.', 'A table for one, please.'),
        P('今、入れますか？', 'Ima, hairemasu ka?', 'Is a table free now?'),
        P('待ち時間はどれくらいですか？', 'Machijikan wa dore kurai desu ka?', 'How long is the wait?'),
        P('メニューをください。', 'Menyuu o kudasai.', 'The menu, please.'),
        P('写真のあるメニューはありますか？', 'Shashin no aru menyuu wa arimasu ka?', 'Do you have a menu with pictures?'),
        P('これをください。', 'Kore o kudasai.', 'This one, please (while pointing).'),
        P('おすすめは何ですか？', 'Osusume wa nan desu ka?', 'What do you recommend?'),
        P('水をください。', 'Mizu o kudasai.', 'Water, please.'),
        P('お酒は飲みません。', 'Osake wa nomimasen.', 'I don’t drink alcohol.'),
        P('ソフトドリンクをください。', 'Sofuto dorinku o kudasai.', 'A soft drink, please.'),
        P('飲み放題なしでください。', 'Nomihoodai nashi de kudasai.', 'Without the all-you-can-drink option, please.'),
        P('辛くしないでください。', 'Karaku shinaide kudasai.', 'Not spicy, please.'),
        P('スープを少なめにしてください。', 'Suupu o sukuname ni shite kudasai.', 'With less soup, please (at a soba shop).'),
        P('持ち帰りはできますか？', 'Mochikaeri wa dekimasu ka?', 'Can I take the rest with me?'),
        P('お会計をお願いします。', 'Okaikei o onegai shimasu.', 'The bill, please.'),
        P('大変おいしかったです。ごちそうさまでした。', 'Taihen oishikatta desu. Gochisoosama deshita.', 'It was delicious. Thank you for the meal.'),
        P('牛肉が食べられません。', 'Gyuuniku ga taberaremasen.', 'I can’t eat beef.'),
        P('豚肉が食べられません。', 'Butaniku ga taberaremasen.', 'I can’t eat pork.'),
        P('エビと甲殻類が食べられません。', 'Ebi to kookakurui ga taberaremasen.', 'I can’t eat shrimp or shellfish.'),
        P('小麦アレルギーがあります。', 'Komugi arerugii ga arimasu.', 'I have a wheat allergy.'),
        P('卵と乳製品が食べられません。', 'Tamago to nyuuseihin ga taberaremasen.', 'I can’t eat eggs or dairy products.'),
        P('ピーナッツアレルギーがあります。', 'Piinattsu arerugii ga arimasu.', 'I have a peanut allergy.'),
    ]),
    ('cafe', 'Café & ice cream', 'カフェ・アイスクリーム', [
        P('これをひとつください。', 'Kore o hitotsu kudasai.', 'One of these, please.'),
        P('これをシングルでください。', 'Kore o shinguru de kudasai.', 'One scoop of this flavour, please.'),
        P('コーンでください。', 'Koon de kudasai.', 'On a cone, please.'),
        P('カップでください。', 'Kappu de kudasai.', 'In a cup, please.'),
        P('店内で食べます。', 'Tennai de tabemasu.', 'I’ll eat it here.'),
        P('持ち帰りです。', 'Mochikaeri desu.', 'To take away.'),
        P('ホットでください。', 'Hotto de kudasai.', 'Hot, please.'),
        P('アイスでください。', 'Aisu de kudasai.', 'Iced, please.'),
    ]),
    ('shop', 'Shops', 'お店', [
        P('見るだけです。ありがとうございます。', 'Miru dake desu. Arigatoo gozaimasu.', 'I’m just looking, thank you.'),
        P('これを見せてもらえますか？', 'Kore o misete moraemasu ka?', 'Could you show me this?'),
        P('これをください。', 'Kore o kudasai.', 'I’ll take this.'),
        P('小さいサイズはありますか？', 'Chiisai saizu wa arimasu ka?', 'Do you have a smaller size?'),
        P('大きいサイズはありますか？', 'Ookii saizu wa arimasu ka?', 'Do you have a bigger size?'),
        P('手作りですか？', 'Tezukuri desu ka?', 'Is it handmade?'),
        P('試着してもいいですか？', 'Shichaku shite mo ii desu ka?', 'May I try it on?'),
        P('袋はいりません。', 'Fukuro wa irimasen.', 'I don’t need a bag.'),
        P('壊れやすいので、丁寧に包んでください。', 'Kowareyasui node, teinei ni tsutsunde kudasai.', 'It’s fragile. Please wrap it well.'),
        P('免税の手続きはできますか？', 'Menzei no tetsuzuki wa dekimasu ka?', 'Can you do the tax-free paperwork?'),
        P('海外への発送はできますか？', 'Kaigai e no hassoo wa dekimasu ka?', 'Can you ship it overseas?'),
        P('何時まで開いていますか？', 'Nanji made hiraite imasu ka?', 'What time do you close?'),
    ]),
    ('market', 'Market', '市場', [
        P('これは何ですか？', 'Kore wa nan desu ka?', 'What is this?'),
        P('少しだけください。', 'Sukoshi dake kudasai.', 'Just a little, please.'),
        P('試食できますか？', 'Shishoku dekimasu ka?', 'May I try a sample?'),
        P('これはどうやって食べますか？', 'Kore wa doo yatte tabemasu ka?', 'How do I eat this?'),
        P('これを調理してもらえますか？', 'Kore o choori shite moraemasu ka?', 'Could you cook this for me?'),
        P('焼いてください。', 'Yaite kudasai.', 'Grilled, please.'),
        P('刺身にしてください。', 'Sashimi ni shite kudasai.', 'As sashimi, please.'),
        P('天ぷらにしてください。', 'Tenpura ni shite kudasai.', 'As tempura, please.'),
        P('調理代はいくらですか？', 'Chooridai wa ikura desu ka?', 'How much is the cooking fee?'),
    ]),
    ('hotel', 'Hotel & apartment', 'ホテル・アパートメント', [
        P('予約しています。〇〇です。', 'Yoyaku shite imasu. ___ desu.', 'I have a reservation. My name is ___.'),
        P('チェックインをお願いします。', 'Chekkuin o onegai shimasu.', 'Check-in, please.'),
        P('荷物を預けたいです。', 'Nimotsu o azuketai desu.', 'I’d like to leave my luggage here.'),
        P('荷物を受け取りに来ました。', 'Nimotsu o uketori ni kimashita.', 'I’ve come to pick up my luggage.'),
        P('チェックアウトをお願いします。', 'Chekkuauto o onegai shimasu.', 'Check-out, please.'),
        P('鍵の使い方を教えてください。', 'Kagi no tsukaikata o oshiete kudasai.', 'Please show me how to use the key.'),
        P('Wi-Fiのパスワードを教えてください。', 'Wi-Fi no pasuwaado o oshiete kudasai.', 'Please tell me the Wi-Fi password.'),
        P('エアコンの使い方を教えてください。', 'Eakon no tsukaikata o oshiete kudasai.', 'Please show me how the air conditioner works.'),
        P('ゴミはどこに出しますか？', 'Gomi wa doko ni dashimasu ka?', 'Where do I put the rubbish?'),
        P('英語を話せるスタッフはいますか？', 'Eigo o hanaseru sutaffu wa imasu ka?', 'Is there an English-speaking member of staff?'),
    ]),
    ('ticket', 'Tickets & sights', 'チケット・観光', [
        P('大人一枚ください。', 'Otona ichimai kudasai.', 'One adult ticket, please.'),
        P('インターネットで予約しています。', 'Intaanetto de yoyaku shite imasu.', 'I have an online reservation.'),
        P('予約の確認画面はこれです。', 'Yoyaku no kakunin gamen wa kore desu.', 'This is my booking confirmation.'),
        P('英語の音声ガイドはありますか？', 'Eigo no onsei gaido wa arimasu ka?', 'Is there an English audio guide?'),
        P('英語の案内はありますか？', 'Eigo no annai wa arimasu ka?', 'Is there a guide in English?'),
        P('英語で説明してもらえますか？', 'Eigo de setsumei shite moraemasu ka?', 'Could you explain it in English?'),
        P('写真を撮ってもいいですか？', 'Shashin o totte mo ii desu ka?', 'May I take photos?'),
        P('何時まで入れますか？', 'Nanji made hairemasu ka?', 'Until what time can I enter?'),
    ]),
    ('airport', 'Airport', '空港', [
        P('国際線ターミナルはどこですか？', 'Kokusaisen Taaminaru wa doko desu ka?', 'Where is the international terminal?'),
        P('ゆいレールの駅はどこですか？', 'Yui Reeru no eki wa doko desu ka?', 'Where is the monorail station?'),
        P('免税品の税関確認はどこでしますか？', 'Menzeihin no zeikan kakunin wa doko de shimasu ka?', 'Where do I get customs confirmation for tax-free goods?'),
        P('このキオスクの使い方を教えてください。', 'Kono kiosuku no tsukaikata o oshiete kudasai.', 'Please show me how to use this kiosk.'),
        P('申告するものはありません。', 'Shinkoku suru mono wa arimasen.', 'I have nothing to declare.'),
    ]),
    ('help', 'If something goes wrong', '困ったとき', [
        P('手伝ってください。', 'Tetsudatte kudasai.', 'Please help me.'),
        P('英語を話せる人を呼んでもらえますか？', 'Eigo o hanaseru hito o yonde moraemasu ka?', 'Could you get someone who speaks English?'),
        P('ここに書いてあることを英語に訳してもらえますか？', 'Koko ni kaite aru koto o eigo ni yaku shite moraemasu ka?', 'Could you translate what is written here?'),
        P('道に迷いました。', 'Michi ni mayoimashita.', 'I’m lost.'),
        P('体調が悪いです。', 'Taichoo ga warui desu.', 'I feel unwell.'),
        P('薬局はどこにありますか？', 'Yakkyoku wa doko ni arimasu ka?', 'Where is a pharmacy?'),
        P('財布をなくしました。', 'Saifu o nakushimashita.', 'I’ve lost my wallet.'),
        P('パスポートをなくしました。', 'Pasupooto o nakushimashita.', 'I’ve lost my passport.'),
        P('警察を呼んでください。', 'Keisatsu o yonde kudasai.', 'Please call the police (110).'),
        P('救急車を呼んでください。', 'Kyuukyuusha o yonde kudasai.', 'Please call an ambulance (119).'),
    ]),
    ('staffsay', 'What staff may say to you', '相手が言うこと', [
        P('いらっしゃいませ。', 'Irasshaimase.', 'Welcome (said as you enter a shop).'),
        P('何名様ですか？', 'Nanmeisama desu ka?', 'How many people?'),
        P('店内でお召し上がりですか？', 'Tennai de omeshiagari desu ka?', 'Eating in?'),
        P('持ち帰りですか？', 'Mochikaeri desu ka?', 'To take away?'),
        P('予約はしていますか？', 'Yoyaku wa shite imasu ka?', 'Do you have a reservation?'),
        P('少々お待ちください。', 'Shooshoo omachi kudasai.', 'Please wait a moment.'),
        P('お待ちのお客様がいます。', 'Omachi no okyakusama ga imasu.', 'There are customers waiting ahead of you.'),
        P('ただいま席をご案内します。', 'Tadaima seki o goannai shimasu.', 'I’ll show you to your table now.'),
        P('〇〇円になります。', '___ en ni narimasu.', 'That comes to ___ yen.'),
        P('現金のみです。', 'Genkin nomi desu.', 'Cash only.'),
        P('カードが使えません。', 'Kaado ga tsukaemasen.', 'The card doesn’t work.'),
        P('お会計はこちらです。', 'Okaikei wa kochira desu.', 'Please pay here.'),
        P('お名前を書いてください。', 'Onamae o kaite kudasai.', 'Please write your name.'),
        P('パスポートを見せてください。', 'Pasupooto o misete kudasai.', 'Please show me your passport.'),
        P('袋はご入用ですか？', 'Fukuro wa gonyuuyoo desu ka?', 'Do you need a bag?'),
        P('本日は売り切れです。', 'Honjitsu wa urikire desu.', 'Sold out today.'),
        P('ラストオーダーです。', 'Rasuto oodaa desu.', 'Last orders.'),
        P('写真はできません。', 'Shashin wa dekimasen.', 'No photos, please.'),
        P('こちらに並んでください。', 'Kochira ni narande kudasai.', 'Please queue here.'),
    ]),
]
G = {k: (en, jp, items) for k, en, jp, items in GROUPS}
ORDER = [k for k, _, _, _ in GROUPS]

TICKET_KEYS = {'kinjo', 'shuri_castle', 'museum', 'shikinaen', 'himeyuri', 'okinawa_world', 'peace_park', 'zakimi', 'naminoue', 'manzamo'}
SHOP_KEYS = {'kokusai', 'depot', 'amdepot', 'depot_seaside', 'tsuboya', 'okashi', 'umikaji', 'ashibinaa', 'yachimun'}
STOP_ROMAJI = {'記念公園前': 'Kinen Kooen-mae', '古島駅前': 'Furujima Eki-mae', '美浜アメリカンビレッジ入口': 'Mihama Amerikan Birejji Iriguchi', '那覇バスターミナル': 'Naha Basu Taaminaru', '玉泉洞前': 'Gyokusendoo-mae', '平和祈念堂入口': 'Heiwa Kinen-doo Iriguchi', 'ひめゆりの塔前': 'Himeyuri no Too-mae', '糸満バスターミナル': 'Itoman Basu Taaminaru', '識名園前': 'Shikinaen-mae', '安里': 'Asato', '座喜味': 'Zakimi', '瀬長島ホテル ウミカジテラス': 'Senagajima Hoteru Umikaji Terasu', 'アウトレットモールあしびなー': 'Autoretto Mooru Ashibinaa', '国際通り入口': 'Kokusai-doori Iriguchi', '座喜味入口': 'Zakimi Iriguchi', '牧志': 'Makishi', '赤嶺駅': 'Akamine Eki'}


def groups_for(s):
    """Which phrase groups a step needs: where the traveller has to talk to somebody there."""
    t, k, m = s[4].lower(), s[11], s[5]
    bus = [r for r in (s[12] if len(s) > 12 and s[12] else []) if r['no'] != 'ゆいレール']
    g = []
    if bus or 'bus' in t[:14] or 'bus terminal' in t or 'yanbaru' in t:
        g.append('bus')
    if m == 'start' and k == 'palette':
        g.append('ticket')
    if any(w in t for w in ('lunch', 'dinner', 'supper', 'breakfast')):
        g.append('restaurant')
    if 'ice cream' in t:
        g.append('cafe')
    if (k == 'condo' and 'check' in t) or (k == 'makishi_sta' and 'check out' in t):
        g.append('hotel')
    if k == 'airport_int':
        g.append('airport')
    if k in TICKET_KEYS:
        g.append('ticket')
    if k == 'market':
        g.append('market')
    if k in SHOP_KEYS or 'souvenir' in t or 'shops' in t:
        g.append('shop')
    if k == 'amvillage':
        g += ['restaurant', 'shop']
    if k == 'churaumi':
        g += ['ticket', 'restaurant']
    if k == 'okinawa_world':
        g.append('restaurant')
    if any(w in t for w in ('home early', 'back to naha', 'return bus', 'home by')):
        g.append('taxi')
    return [x for i, x in enumerate(g) if x not in g[:i]]


def spec_for(s, next_rides=()):
    """What a step needs, kept short so that it fits in a page's data: the group keys and the bus stop to fill in."""
    g = groups_for(s)
    if not g:
        return None
    own = [r for r in (s[12] if len(s) > 12 and s[12] else []) if r['no'] != 'ゆいレール']     # the buses of this step; a monorail ride never fills the bus phrases
    t = s[4].lower()
    ahead = t.startswith(('bus ', 'naha bus terminal', 'yanbaru'))          # the bus leaves at the next step: its stop is the one to ask for
    rid = [r for r in (own or (next_rides if ahead else [])) if r['no'] != 'ゆいレール' and r['alight'] in STOP_ROMAJI]
    return dict(g=g + ['basic'], st=[rid[0]['alight'], STOP_ROMAJI[rid[0]['alight']], rid[0]['alight_en']] if rid else None)


def expand(spec):
    """The phrases of one step from its spec: the bus stop first, then the step's groups, basics last."""
    if not spec:
        return []
    out = []
    if spec.get('st'):
        st, rm, en = spec['st']
        out += [dict(g='bus', ja='このバスは「%s」に行きますか？' % st, romaji='Kono basu wa "%s" ni ikimasu ka?' % rm, en='Does this bus go to %s?' % en),
                dict(g='bus', ja='「%s」に着いたら教えてください。' % st, romaji='"%s" ni tsuitara oshiete kudasai.' % rm, en='Please tell me when we get to %s.' % en)]
    for key in spec['g']:
        out += [dict(p, g=key) for p in G[key][2]]
    return out


def phrases_for(s, next_rides=()):
    return expand(spec_for(s, next_rides))


def js_groups():
    """The groups as compact arrays for the pages: key -> [[ja, romaji, en], ...]"""
    return {k: [[p['ja'], p['romaji'], p['en']] for p in G[k][2]] for k in ORDER}


# ------------------------------------------------------------------ the shared page code
PHR_CSS = """
/* phrasebook: collapsed in each step, one phrase opens full screen in large type */
.pbwrap{margin:18px 0 6px;border-top:1px solid var(--border,#dfe2e7);padding-top:10px;font-size:.8rem}
.pbwrap>summary{cursor:pointer;font-weight:600;min-height:32px;padding:4px 0}
.pbwrap>.phr{margin:6px 0 0}
.phr{padding:0;--phr-bg:var(--muted,#f1f2f4);--phr-fg:var(--foreground,#1a1c21);--phr-line:var(--border,#dfe2e7);--phr-mut:var(--muted-foreground,#5f6672);--phr-card:var(--card,#fff);
  margin:8px 0 0;border:1px solid var(--phr-line);border-radius:9px;background:var(--phr-bg);font-size:.78rem}
.phr>summary{list-style:none;cursor:pointer;padding:8px 10px;min-height:38px;display:flex;align-items:center;gap:6px;font-weight:600;color:var(--phr-fg);touch-action:manipulation}
.phr>summary::-webkit-details-marker{display:none}
.phr>summary::before{content:"🗣"}
.phr>summary::after{content:"＋";margin-left:auto;color:var(--phr-mut);font-weight:400;font-size:1rem}
.phr[open]>summary::after{content:"－"}
.phr>summary span{font-weight:400;color:var(--phr-mut);font-size:.72rem}
.phr-l{display:flex;flex-direction:column;gap:0;padding:0 6px 6px}
.phr-g{margin:6px 2px 2px;font-size:.68rem;font-weight:600;letter-spacing:.03em;text-transform:uppercase;color:var(--phr-mut)}
.phr-i{display:grid;grid-template-columns:1fr;gap:1px;text-align:left;font:inherit;padding:8px 9px;border:0;border-top:1px solid var(--phr-line);background:var(--phr-card);color:var(--phr-fg);cursor:pointer;touch-action:manipulation}
.phr-i .ja{font-size:1.02rem;font-weight:600;line-height:1.35}
.phr-i .romaji{font-size:.8rem;color:var(--phr-fg);opacity:.82;line-height:1.3}
.phr-i .en{font-size:.76rem;color:var(--phr-mut);line-height:1.35}
.phr-i:active{background:var(--phr-bg)}
.phr-ov{position:fixed;inset:0;z-index:1000;background:#fff;color:#111;display:flex;align-items:center;justify-content:center;margin:0;
  padding:max(14px,env(safe-area-inset-top)) max(18px,env(safe-area-inset-right)) max(14px,env(safe-area-inset-bottom)) max(18px,env(safe-area-inset-left));touch-action:none;overscroll-behavior:contain}
.phr-ov[hidden]{display:none}
.phr-ov button:disabled{opacity:.3}
.phr-ov .phr-card{max-width:1100px;width:100%;text-align:center;line-height:1.3}
.phr-ov .phr-ja{font-weight:700;letter-spacing:.02em;overflow-wrap:anywhere;word-break:break-word}
.phr-ov.n1 .phr-ja{font-size:clamp(40px,17vmin,112px)}
.phr-ov.n2 .phr-ja{font-size:clamp(32px,12.5vmin,86px)}
.phr-ov.n3 .phr-ja{font-size:clamp(26px,9.2vmin,62px)}
.phr-ov .phr-romaji{font-size:clamp(19px,4.4vmin,30px);color:#333;margin-top:.5em}
.phr-ov .phr-en{font-size:clamp(13px,2.7vmin,20px);color:#666;margin-top:1em}
.phr-ov .phr-cnt{font-size:.78rem;color:#999;margin-top:.6em}
.phr-ov button{position:absolute;z-index:2;width:48px;height:48px;border-radius:50%;border:1px solid #ddd;background:#fff;color:#111;font:inherit;font-size:1.5rem;line-height:1;cursor:pointer;display:grid;place-items:center;touch-action:manipulation}
.phr-ov .phr-x{top:max(10px,env(safe-area-inset-top));right:max(10px,env(safe-area-inset-right))}
.phr-ov .phr-p{left:max(8px,env(safe-area-inset-left));top:50%;margin-top:-24px}
.phr-ov .phr-n{right:max(8px,env(safe-area-inset-right));top:50%;margin-top:-24px}
@media (orientation:landscape) and (max-height:500px){.phr-ov .phr-en{margin-top:.5em}.phr-ov .phr-romaji{margin-top:.3em}.phr-ov .phr-cnt{display:none}
  .phr-ov .phr-x,.phr-ov .phr-p,.phr-ov .phr-n{width:40px;height:40px;font-size:1.3rem;margin-top:-20px}}
"""

PHR_HTML = ('<div class="phr-ov" id="phr-ov" hidden role="dialog" aria-label="Show this to the staff">'
            '<button type="button" class="phr-x" id="phr-x" aria-label="Close">✕</button>'
            '<button type="button" class="phr-p" id="phr-p" aria-label="Previous phrase">‹</button>'
            '<button type="button" class="phr-n" id="phr-n" aria-label="Next phrase">›</button>'
            '<div class="phr-card"><div class="phr-ja" lang="ja"></div><div class="phr-romaji"></div><div class="phr-en"></div><div class="phr-cnt"></div></div></div>\n')

PHR_JS = r"""
/* phrasebook: every .phr-i opens its phrase full screen; the list it belongs to is read from the nearest .phr */
(function(){
  var ov=null,cur=null,wl=null;
  function esc(x){return String(x).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});}
  function wake(){try{if('wakeLock' in navigator&&!wl){navigator.wakeLock.request('screen').then(function(l){wl=l;}).catch(function(){});}}catch(e){}}
  function render(){var p=cur.l[cur.i],n=p.ja.length;ov.className='phr-ov'+(n<=9?' n1':n<=19?' n2':' n3');
    ov.querySelector('.phr-ja').textContent=p.ja;ov.querySelector('.phr-romaji').textContent=p.romaji||'';ov.querySelector('.phr-en').textContent=p.en;
    ov.querySelector('.phr-cnt').textContent=(cur.i+1)+' / '+cur.l.length;ov.querySelector('.phr-p').disabled=cur.i===0;ov.querySelector('.phr-n').disabled=cur.i===cur.l.length-1;}
  function open(l,i){if(!ov)return;cur={l:l,i:Math.max(0,Math.min(l.length-1,i))};render();ov.hidden=false;wake();}
  function close(){if(!ov)return;ov.hidden=true;cur=null;if(wl){try{wl.release();}catch(e){}wl=null;}}
  function go(d){if(cur){cur.i=Math.max(0,Math.min(cur.l.length-1,cur.i+d));render();}}
  function rows(l){var h='',last='';l.forEach(function(p,i){if(p.g!==last){h+='<div class="phr-g">'+esc((PHR.names&&PHR.names[p.g])||'')+'</div>';last=p.g;}
    h+='<button type="button" class="phr-i" data-i="'+i+'"><span class="ja" lang="ja">'+esc(p.ja)+'</span><span class="romaji">'+esc(p.romaji||'')+'</span><span class="en">'+esc(p.en)+'</span></button>';});return h;}
  function html(l,label){if(!l||!l.length)return '';var k='L'+(PHR.n=(PHR.n||0)+1);PHR._l=PHR._l||{};PHR._l[k]=l;   /* a map page keeps the list of the step it shows */
    return '<details class="phr" data-k="'+k+'"><summary>'+esc(label||'Talk to the staff')+'<span>'+l.length+' phrases</span></summary><div class="phr-l">'+rows(l)+'</div></details>';}
  function expand(sp){if(!sp)return [];var l=[],G=PHR.g||{};if(sp.st){l.push({g:'bus',ja:'このバスは「'+sp.st[0]+'」に行きますか？',romaji:'Kono basu wa "'+sp.st[1]+'" ni ikimasu ka?',en:'Does this bus go to '+sp.st[2]+'?'});
    l.push({g:'bus',ja:'「'+sp.st[0]+'」に着いたら教えてください。',romaji:'"'+sp.st[1]+'" ni tsuitara oshiete kudasai.',en:'Please tell me when we get to '+sp.st[2]+'.'});}
    (sp.g||[]).forEach(function(k){(G[k]||[]).forEach(function(a){l.push({g:k,ja:a[0],romaji:a[1],en:a[2]});});});return l;}
  function fill(el,s){if(el)el.innerHTML=html(s&&s.length>13?expand(s[13]):null);}
  function heading(d){d.innerHTML='<summary>Talk to the staff<span>'+list(d.getAttribute('data-k')||'').length+' phrases</span></summary><div class="phr-l"></div>';}   /* a bare shell of a step gets its heading */
  function list(k){return !k?[]:k.charAt(0)==='L'?((PHR._l||{})[k]||[]):k.slice(0,2)==='g:'?expand({g:[k.slice(2)]}):expand(PHR.s[k]);}
  document.addEventListener('toggle',function(e){var d=e.target,k=d&&d.getAttribute?d.getAttribute('data-k'):null;if(!k||!d.open)return;   /* a gallery section opened: write its rows */
    if(k.charAt(0)!=='L')d.querySelector('.phr-l').innerHTML=rows(list(k));},true);
  document.addEventListener('click',function(e){var b=e.target.closest?e.target.closest('.phr-i'):null;if(!b)return;
    var d=b.closest('.phr'),l=list(d.getAttribute('data-k')||'');if(l&&l.length)open(l,Math.min(l.length-1,+b.getAttribute('data-i')||0));});
  document.addEventListener('DOMContentLoaded',function(){ov=document.getElementById('phr-ov');if(!ov)return;
    var sh=document.querySelectorAll('details.phr');for(var si=0;si<sh.length;si++){if(!sh[si].querySelector('summary'))heading(sh[si]);}
    document.getElementById('phr-x').addEventListener('click',close);document.getElementById('phr-p').addEventListener('click',function(){go(-1);});
    document.getElementById('phr-n').addEventListener('click',function(){go(1);});
    document.addEventListener('keydown',function(e){if(ov.hidden)return;if(e.key==='Escape')close();else if(e.key==='ArrowLeft')go(-1);else if(e.key==='ArrowRight')go(1);});
    document.addEventListener('visibilitychange',function(){if(!ov.hidden)wake();});});
  var P=window.PHR=window.PHR||{};   /* keeps the data lines that were read before this script */
  P.open=open;P.close=close;P.fill=fill;P.html=html;P.rows=rows;P.names=P.names||{};P.g=P.g||{};P.s=P.s||{};P.expand=expand;P.list=list;
})();
"""


def e(x):
    return _h.escape(str(x), quote=True)


def phr_html(key, spec, label='Talk to the staff', shell=False):
    """The collapsed section of one step. The rows are written by the page script when it is opened (the page keeps
    one copy of every phrase group, and each step only says which groups it needs)."""
    if not spec:
        return ''
    if shell:                # the chat page: no markup at all; the page script puts the collapsed section of the step into its card when it loads (the chat page has a size limit)
        return ''
    n = len(expand(spec))
    return ('<details class="phr" data-k="%s"><summary>%s<span>%d phrases</span></summary><div class="phr-l"></div></details>'
            % (e(key), e(label), n))


def phrasebook_html():
    """The whole phrasebook as one collapsed section (picture guide), one collapsed group after the other."""
    parts = []
    for k in ORDER:
        en, jp, items = G[k]
        parts.append('<details class="phr pb" data-k="g:%s"><summary>%s · %s<span>%d phrases</span></summary><div class="phr-l"></div></details>'
                     % (e(k), e(en), e(jp), len(items)))
    n = sum(len(G[k][2]) for k in ORDER)
    return ('<details class="pbwrap" id="phrasebook"><summary>Phrasebook: Japanese to say or to show · %d phrases</summary>\n'
            '<p class="know">Tap any phrase to show it full screen, in large type, to the staff. Turn the phone sideways for the widest view. The middle line of a phrase is how to say it: read every vowel short and clear (a as in ah, i as in ee, u as in oo, e as in eh, o as in oh) and hold a double vowel a little longer. Each step that involves talking to somebody also carries its own short list, collapsed.</p>\n%s\n</details>\n'
            % (n, '\n'.join(parts)))
