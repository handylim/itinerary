# Verification report E – PayPay, contactless bank cards on the monorail and buses, Tsuboya pottery street (checked 2026-12-06)

Format: fact | short quote | URL | note. Everything was read on 6 Dec 2026.

**How the sources were read.** `paypay.ne.jp` and `about.paypay.ne.jp` refuse this network. PayPay's own block page says "海外からの利用を制限しています このサービスが使えるのは日本国内のみです" (https://static.paypay.ne.jp/pages/overseas-home/blocked.html), and `about.paypay.ne.jp` and `smbc-card.com` answered 404 or 403. For PayPay this report therefore quotes
(a) Wayback Machine snapshots of the official pages, with the snapshot date, and
(b) the search engine's copy of the live page of 6 Dec 2026, marked "search copy".
Sentences marked (a) and (b) agree wherever both exist. All other pages were read live.

---

## A. PayPay

### A1. What it is and how a payment works

- **What it is.** "QRコードで支払うキャッシュレス決済のスマホアプリ" – https://paypay.ne.jp/ (search copy). The money is taken from a PayPay balance or a linked Japanese card or bank app (A2).
- **Two ways to pay at a shop.** "店頭でのお支払い方法 / アプリのバーコードを見せてお店側が読み取る … 画面を店員に見せ、バーコードを読んでもらいます / お店のQRコードを自分で読み取る … お店に置かれたQRコードを読み取ります" – https://paypay.ne.jp/guide/store-payment/ (search copy).
  - Shop scans the phone (store-scan): the app shows a barcode/QR code and the staff reads it.
  - You scan the shop (user-scan): "PayPayアプリホーム画面の［スキャン］をタップ / 店頭に設置してあるQRコードをスキャン / 金額を入力して画面を店員に見せたら［支払う］を選択" – https://paypay.ne.jp/help/c0031/ (search copy).
  - Same thing in the beginner's guide: "店頭でPayPayのマークを確認したら、QRコードを店員に見せる、またはお店のQRコードをスキャンして支払います。" – https://paypay.ne.jp/start/ (search copy).
- **Amounts.** "PayPay残高は1円単位でお買い物にご利用いただけます。" – https://paypay.ne.jp/guide/payment/ (Wayback 2026-10-28).
- **No contactless card and no NFC involved.** It is a QR/barcode app that needs a PayPay account (A4). A foreign bank card cannot be "used through PayPay".

### A2. Where the money comes from

**Ways to pay** ("支払い方法は4種類", the page then lists five) – https://paypay.ne.jp/guide/payment/ (Wayback 2026-10-28):
1. "チャージしたPayPay残高からPayPayアプリで支払う"
2. "チャージしたPayPay残高からPayPay残高カードで支払う"
3. "登録したPayPayクレジットまたは一部の三井住友カード（※1）から支払う"
4. "PayPayアプリに連携したPayPay銀行アプリでPayPayデビット（旧PayPay銀行残高）から支払う"
5. "クレジットカード（※2）で購入した他社カード利用券で支払う"

**How the balance is charged** – https://paypay.ne.jp/guide/charge/ (Wayback 2026-11-14): "銀行口座 / PayPayカード / ソフトバンク・ワイモバイルまとめて支払い / 現金（セブン銀行ATM・ローソン銀行ATMの利用）/ Yahoo!フリマ・Yahoo!オークションの売上金 / PayPayクレジット / 振込チャージ".

| Funding source | What it needs | Realistic for a short-term foreign visitor? |
| --- | --- | --- |
| Bank account | "銀行口座の登録をするためには事前の本人確認が必要です。" (https://paypay.ne.jp/guide/bank/, search copy). The list of accepted institutions is Japanese only: "約1,000社（2026年9月現在）の金融機関に対応しています。" (https://paypay.ne.jp/guide/bank-list/, Wayback 2026-10-14; the list runs from 愛知銀行 to 信用金庫 and JAバンク and names no foreign bank) | No |
| PayPay Bank (PayPayデビット) | a PayPay Bank account linked to the app. Opening conditions for non-residents were not checked → UNVERIFIED | No, in practice |
| Credit card | own-name Visa or Mastercard **credit** card (A3); prepaid cards and cards issued abroad "登録できない場合があります" | No (see A3) |
| PayPay Card / PayPay Credit | "「PayPayカード」は、「PayPayクレジット」（青画面）に登録できる唯一のクレジットカードです。" (https://paypay.ne.jp/notice/20260701/c-card_voucher/, Wayback 2026-09-22) | No |
| Cash into the balance | "セブン銀行ATMやローソン銀行ATMから現金でPayPay残高にチャージが可能です。手数料がかからず … セブン銀行、ローソン銀行の口座は必要ありません。" (https://paypay.ne.jp/help/c0087/, Wayback 2026-12-04). The limit table lists ATM charging for unverified accounts too (A4) | The only realistic funding source, **but it still needs a PayPay account, i.e. a Japanese phone number (A4)** |

### A3. Can a credit or debit card issued outside Japan be registered?

**Answer: no, not as a supported option.** PayPay's own help pages say such cards may fail to register and tell the reader to prepare another way to pay. Debit cards are not among the registrable cards at all (the pages speak of credit cards only). No PayPay function for registering overseas-issued cards was found to be live in December 2026, and no official announcement of one was found.

- **Which cards can be registered.** "登録できるクレジットカードのブランドは、以下の2種類です。ご本人名義のクレジットカードを登録してください。VISA / Mastercard" and "プリペイドカードや海外で発行したクレジットカードは、登録できない場合があります。登録できない場合は別の登録可能なクレジットカードをご用意ください。" – https://paypay.ne.jp/help/c0063/ (Wayback 2026-05-19; the same sentences are in the search copy of 6 Dec 2026).
- **Registration failures.** "プリペイドカードや海外発行のクレジットカードを登録しようとしている" is listed as a reason for a failed registration, and "プリペイドカードや海外発行のクレジットカードは登録できない場合があります。他のお支払い方法をご用意ください。" – https://paypay.ne.jp/help/c0074/ (Wayback 2026-05-19; same wording in the search copy). Also https://paypay.ne.jp/help/c0064/ (Wayback 2026-05-19).
- **What changed in 2026.** Direct payment with other companies' credit cards ended on 31 Aug 2026: "PayPayカード、一部の三井住友カード以外のクレジットカードでの決済は2026年8月31日に提供を終了しました。" – https://paypay.ne.jp/guide/card-vouchers/ (Wayback 2026-09-22) and https://paypay.ne.jp/guide/card/ (search copy). Since then: "2026年9月以降、PayPay のお支払いで他社クレジットカードを利用する場合、他社カード利用券の購入が必須となります。" "購入金額は10,000円単位で設定できます。月の購入上限は25万円までです。" "一部のクレジットカードでは購入ができない場合があります。" – https://paypay.ne.jp/help/c0551/ (Wayback 2026-09-22). The voucher must be bought with a registered card: "ご利用いただける他社クレジットカードの国際ブランドは、引き続きVisa・Mastercardのみとなります。" "他社クレジットカードの登録および「他社カード利用券」の購入時には、本人認証サービス（3Dセキュア）が必要です。" – https://paypay.ne.jp/notice/20260701/c-card_voucher/ (Wayback 2026-09-22).
- **So in December 2026** a foreign card would have to (1) pass registration, which PayPay says may fail for cards issued abroad, and (2) buy ¥10,000-unit vouchers. Neither is offered to visitors.
- **About "2025 reports":** no official PayPay statement from 2025 or 2026 about accepting overseas-issued cards in the app was found in the searches of 6 Dec 2026 → the reports are UNVERIFIED. What *was* expanded for inbound visitors is the opposite direction: **foreign wallet apps paying at PayPay merchants** (A5).
- **Do not confuse this with 海外支払いモード.** That is for Japanese PayPay users paying abroad: "海外支払いモードは、海外の対象加盟店でPayPay支払いができる機能です。2025年9月24日以降、順次利用可能です。" – https://paypay.ne.jp/help/c0478/ (search copy).

### A4. What is needed to create an account; verification; limits

- **Phone number.** "PayPayをご利用いただくときに必要なものは以下です。PayPayアプリのダウンロード / SMS認証が可能なスマートフォン … また、海外の携帯電話番号は利用できません。日本の携帯電話番号をご用意ください。" – https://paypay.ne.jp/help/c0032/ (Wayback 2026-05-19; same sentence in the search copy).
- **All five sign-up routes end with a phone check**: phone number, Yahoo! JAPAN ID, SoftBank/Y!mobile/LINEMO line, Google account, Apple account – "アカウント登録には、SMS認証コードを受信できる端末（スマートフォンのご契約）が必要です。登録方法は下記5パターンです。" and, for the Google/Apple routes, "ご利用の携帯電話番号で電話番号認証を実施" – https://paypay.ne.jp/help/c0009/ (Wayback 2026-05-19). Whether a short-term travel eSIM with a Japanese number is accepted is not stated → UNVERIFIED.
- **This is the real barrier for the traveller.** A foreign tourist without a Japanese number cannot open an account, whatever card they hold.
- **Identity verification (本人確認, eKYC) – documents.** "本人確認書類（マイナンバーカード、運転免許証、在留カード、特別永住者証明書のいずれか1点）が必要です。" "2026年10月28日より、本人確認は12歳以上の方のみが申請いただけます。" – https://paypay.ne.jp/guide/auth/ (Wayback 2026-11-23). A passport is not on the list. Foreign nationals: "在留期間が無期限ではないお客様は、在留期限を確認するため、マイナンバーカードによる本人確認 … 、在留カード、特別永住者証明書での本人確認が必要です。" and "在留カードの有効期限が申請時点で90日以上残ってる必要があります。" – https://paypay.ne.jp/help/c0118/ (Wayback 2026-10-28). "2026年6月14日以降に発行の在留カードおよび特別永住者証明書は、当面の間、「PayPay」の本人確認書類としてはご利用いただけません。" – https://paypay.ne.jp/notice/20260707/f-ekyc/ (search copy). These are documents for residents; a tourist has none of them.
- **Is verification mandatory before paying? No.** It unlocks extra features: "本人確認手続きをすると銀行口座の登録やPayPayマネーが利用できるようになります。" (help/c0118, as above); "本人確認するとできること: 迅速に全額補償を受けられる / PayPayステップの付与対象 / 銀行口座からチャージ・出金ができる / 使えるサービス・お店が広がる" (guide/auth, as above). The limit table has a column for unverified users.
- **Limits** – https://paypay.ne.jp/help/c0043/ (Wayback 2026-10-28), per 24 hours and per 30 days:
  - PayPay balance, verified: "100万円※6 / 200万円"; "※6 本人確認が未完了の場合は、50万円/過去24時間となります。" → unverified: ¥500,000 per 24 hours, ¥2,000,000 per 30 days.
  - Registered credit card (PayPay Card / Sumitomo Mitsui Card, with 3-D Secure): "2万円 / 5万円".
  - Charging from a bank account: verified "100万円 / 200万円", unverified "50万円 / 200万円". Cash at Seven Bank / Lawson Bank ATMs: "50万円 / 200万円" in both columns.
  - An unverified account's balance is "PayPayマネーライト" (cannot be withdrawn): "本人確認が済んでいる場合は「PayPayマネー」、済んでいない場合は「PayPayマネーライト」でチャージとなります。" – https://paypay.ne.jp/help/c0087/ (Wayback 2026-12-04).

### A5. Practical alternatives for paying by phone (short)

- **Use the foreign Mastercard debit card itself, by contactless, where it is accepted.** The service is defined by card brand and the contactless mark, not by issuing country:
  - Yui Rail: "タッチ決済対応のカード（クレジット・デビット・プリペイド）や、同カードが設定されたスマートフォン等を、自動改札機に新たに設置する専用リーダにタッチすることで" and "お手持ちのスマートフォンやスマートウォッチ等の端末でも利用可能です。 … スマートフォン等への登録方法は、ご契約のカード発行会社へお問い合わせください。" – https://www.yui-rail.co.jp/ticketinfo-ticket/ticketinfo/タッチ決済乗車サービスについて/
  - Buses: "2025年6月30日（月）から、Mastercard（…）ブランドの各種カード（クレジット、デビット、プリペイド）およびそれらを設定したスマートフォン等でも、タッチ決済の取り扱いを開始いたします。" "訪日外国人を含む路線バス、船舶利用者の決済の利便性" – https://www.ryugin.co.jp/corporate/news/86442/ (2025-06-24).
  - Whether a particular foreign card can be put into Apple Pay or Google Wallet depends on the issuer; Apple's and Google's own pages were not checked → UNVERIFIED. The physical card is the safe choice.
- **Home-country wallet at PayPay merchants – live, with conditions.**
  - "「Alipay+」は、海外のQRコード決済サービスをPayPay加盟店で利用できる、訪日外国人向けのサービスです。連携済みのQRコード決済サービスを利用しているユーザーは、日本に訪れた際、PayPayのQRコードで決済ができます。" – https://paypay.ne.jp/help-merchant/b0076 (Wayback 2026-08-12).
  - Linked wallets on that page: Alipay (China), AlipayHK (Hong Kong), BigPay (Thailand, Malaysia, Singapore), Bluecode (Germany, Austria), Changi Pay (Singapore), GCash (Philippines), HelloMoney by AUB (Philippines), Hipay (Mongolia), HUMO (Uzbekistan), K PLUS (Thailand), Kakao Pay (Korea), Kaspi.kz (Kazakhstan), MoMo (Vietnam), Mpay (Macau), MyPB (Malaysia), NAVER Pay (Korea), NayaPay (Pakistan), OCBC Digital (Singapore), SCB Planet Plus (Thailand), ShopeePay (Singapore, Thailand), Tinaba (Italy), Toss (Korea), Touch'n Go eWallet (Malaysia), TrueMoney (Thailand), VCB Digibank (Vietnam), Zalopay (Vietnam).
  - How: "連携している決済サービスのアプリで、ユーザーが店頭に設置しているQRコードを読み取る「ユーザースキャン」方式で決済します。店頭の端末でユーザーのQRコードを読み取る「ストアスキャン」方式 … は利用できません。"
  - Not every PayPay shop: "以下の加盟店を除くPayPay加盟店がAlipay+サービスを利用できます。マネー限定加盟店 / 残高限定加盟店 / ストアスキャン方式の加盟店 / オンライン決済加盟店 / DynamicQR（動的QR）を利用している加盟店（自動販売機など）" and "PayPay加盟店がAlipay+サービスを導入するには、PayPay for Businessから利用開始の手続きが必要です。" (same page). Whether Zakimi Soba ("cash or PayPay", B3) accepts these wallets is not stated anywhere → carry cash.
  - Scale, 2026: "これにより、Alipay+ とHIVEXとあわせて、17の国と地域における35の海外決済サービスが利用可能となり、訪日外国人の約8割を占める国や地域のキャッシュレス決済サービスが利用できるようになりました。" – https://paypay.ne.jp/notice-merchant/20260629/n-01 (search copy). "Users of 36 cashless payment services from 17 countries and regions will be able to make payments at PayPay merchants" (UnionPay App added) and "When users pay with an overseas cashless payment service via a PayPay QR code, they enter the purchase amount in Japanese yen and the amount is automatically converted into their local currency." – https://about.paypay.ne.jp/en/pr/20260903/01/ (press release of 3 Sept 2026, search copy; the site itself was not reachable).
  - A concrete example on the itinerary's own transport: Yanbaru Express Bus – "PayPay・Alipay・auPAY / 車両に設置したQRコードを、お客様ご自身で読み取って決済していただく方式です。※AlipayのQRコードは設置していませんので、ご利用の方はPayPayのQRコードをご利用下さい。" – https://yanbaru-expressbus.com/about-payment/
  - This only helps if the traveller already uses one of these wallets. Which country the traveller is from is not known.

---

## B. Contactless bank cards on the Okinawa monorail and buses

### B1. Yui Rail (monorail)

- **Cards.** "Visa、Mastercard🄬、JCB、American Express、Diners Club、Discover、銀聯(ぎんれん)" and "タッチ決済対応マークのある … タッチ決済対応カードがご利用いただけます。" – https://www.yui-rail.co.jp/ticketinfo-ticket/ticketinfo/タッチ決済乗車サービスについて/ (live; page undated).
- **Where.** "対象駅：沖縄都市モノレール線 全19駅".
- **Since when.** "2025年3月28日（予定）に、沖縄都市モノレールの全駅で … タッチ決済対応のカード（クレジット、デビット、プリペイド）や、同カードが設定されたスマートフォン等による鉄道乗車サービスを開始する" – https://www.visa.co.jp/about-visa/newsroom/press-releases/nr-jp-250206.html (2025-02-06).
- **No registration.** "事前の登録は必要ありません。タッチ決済対応のカードを改札機にかざすだけで入出場いただけます。"
- **Rules that matter.** "カードの名義人以外の方がタッチ決済を利用して乗車できません。" "1枚のカードで複数人利用は可能でしょうか？: ご利用いただけません。" "同じカード番号でも、入出場時で異なる媒体を使用できません。（例）カードで入場した場合、スマートフォン等に登録した媒体で出場することはできません。" "タッチ決済での小児運賃は適用されません。" "タッチ決済で乗車した場合は振替輸送の対象外です。" Debit and prepaid cards are charged "翌日" (same page).
- **Cards issued abroad.** The operator's page states no restriction and no explicit permission. The launch release says the aim is "近年増加する訪日外国人等の幅広いお客様への利便性向上を図ります。" and that touch payment is "国内外で展開されている国際標準の … 決済方法" (Visa release, as above). So: brand rule only; a sentence "cards issued abroad work" was not found → implied, not stated.
- **Transit IC cards.** "ゆいレールでは、Suicaと相互利用する以下の交通系ICカードもご利用可能です。Kitaca、PASMO、manaca／マナカ、TOICA、PiTaPa、ICOCA、はやかけん、nimoca、SUGOCA（各カードのモバイル端末に搭載されたデバイスでも利用可能です）" – https://www.yui-rail.co.jp/ticketinfo-ticket/ticketinfo/suica/ (live). OKICA also works (see B2).

### B2. Local buses

**Summary: contactless bank cards work only on a short list of routes. Suica/PASMO etc. do not work on any Okinawa local bus; the local IC card is OKICA.**

Okinawa Prefecture's bus information site (page undated, read 6 Dec 2026), table "キャッシュレス決済 – キャッシュレス決済に対応している事業者のみ掲載しています" – https://www.kotsu-okinawa.org/index_info1.html:

| Operator | OKICA | Credit card | Transit IC (Suica etc.) |
| --- | --- | --- | --- |
| ゆいレール | ○ | ○ | ○ |
| 那覇バス | ○ | △※1 | - |
| 琉球バス交通 | ○ | △※1 | - |
| 沖縄バス | ○ | △※1 | - |
| 東陽バス | ○ | △※1 | - |
| 東京バス TK01 02 03 04 | - | ○ | - |
| やんばる急行バス | - | ○ | ○（PiTaPaを除く） |

"※1 以下の系統が対応しています。高速バス 111番・117番・152番、 名護行 20番・120番、 読谷行 28番・29番・228番、 豊崎行 95番". よなバス and the Yomitan village bus are not in the table at all.

Operator by operator:

**Ryukyu Bus (琉球バス交通)** – https://daiichibus.co.jp/ (one site for Ryukyu Bus and Naha Bus)
- Touch payment "一部路線に導入しております。乗車時はドア付近のリーダー、降車時は料金箱付近のリーダーにタッチしてください。" "※タッチ決済対応ステッカーが貼付された車両のみご利用いただけます。" "※一部便につきましては車両の都合上対応していない場合がございます" – https://daiichibus.co.jp/scheduled-bus/how-to-ride/ (live).
- Routes and dates: "3/27日(水)より、クレジットカード等のタッチ決済による乗車サービスを開始致します。【対象路線】高速バス 111・117番 / 琉球バス交通 20・120番 / 那覇バス 95番" – https://daiichibus.co.jp/news/2024032701/ (2024-03-27). "琉球バス交通が運行する、28番・29番・152番・228番にクレジットカード等によるタッチ決済の運用を開始いたします。" "運用開始日 2026年8月1日（土）" – notice PDF linked from https://daiichibus.co.jp/news/2026072301/ (2026-07-31; PDF read by OCR and by eye). The same page adds "その他、111・117番線、20・120番線、95番線でも現在ご利用可能です。"
- Brands (notice PDF): contactless mark, VISA, Mastercard, JCB, American Express, Diners Club, Discover, UnionPay. Mastercard arrived later than the others: in March 2024 the list was "Visa、JCB、American Express、Diners Club、Discover、銀聯 ※ MastercardⓇのブランドついては、今後追加予定" – https://prtimes.jp/main/html/rd/p/000000462.000032321.html (2024-03-26), added on 2025-06-30 (Ryukyu Bank 86442, A5).
- Use: "① 乗車時にタッチしてください。 ② 降車時もタッチしてください。" and "※車両の点検等により、タッチ決済を利用できない場合もございます。その際は現金でのお支払いとなりますので、現金のご準備をお願いいたします。" (notice PDF).
- **IC cards: no Suica/PASMO.** "20.路線バスでSuicaやPASMOは使えますか？ いいえ。交通系ICカードはOKICAのみご利用いただけます。路線バスの運賃は現金、OKICA でお支払いいただけます。" – https://daiichibus.co.jp/faq/ (live).
- **Routes without touch payment** (not in either list): 82 (玉泉洞糸満線), 83 (玉泉洞線), 54 (前川線), 89 (糸満線, jointly with Okinawa Bus). Route ownership per the operators' own fare-table page https://daiichibus.co.jp/news/2024030701/ (fare tables dated R6.4.1): "琉球バス交通 … ■82番 玉泉洞糸満線 … ■83番 玉泉洞線 東風平経由 … ■54番 前川線 … ■89番 糸満線（共同運行）". Cash or OKICA only.
- Cash rules: "お釣りは出ないためちょうどの金額を入れてください" "バス車内では千円札・500円玉・100円玉・50円玉の両替はできます。" (how-to-ride page); "２千円以上の紙幣の両替はできません。" (FAQ 26).

**Okinawa Bus (沖縄バス)**
- At launch (27 March 2024) its touch-payment routes were "20、120 … 沖縄バス、琉球バス交通", "111、117 … 沖縄バス、那覇バス、琉球バス交通" and a Yomitan line printed as "28、29、28 | 那覇BT、おもろまち駅前～読谷BT | 沖縄バス" (the third number must mean 228, the 読谷おもろまち線) – https://www.ryugin.co.jp/corporate/news/72515/ (2024-03-26). The prefecture table (above) lists only 111, 117, 152, 20, 120, 28, 29, 228, 95.
- 43 and 143: "143番/43番の路線バスは … 現金だけでなく、クレジットカードのタッチ決済やOKICAもご利用いただけます" – https://x.com/okinawa_bus/status/2110873481932165552 (official account, 16 Oct 2026).
- The airport limousine: "2026年4月よりバス車内にてタッチ決済の運用を開始いたしました。" "※実証実験のため予告なしに運用を終了する場合がございます。" – https://okinawabus.com/wp/ma_news/14488/
- Its general "how to ride" page describes cash only: "運賃箱の運賃投入口へ運賃を投入してください。尚、沖縄バス株式会社で採用されている運賃箱はお釣りが出ませんので、両替してから運賃を投入してください。" – https://okinawabus.com/wp/rb/rb_userguide/rb_ridemethod/ (live).
- IC cards: OKICA yes, Suica etc. no (prefecture table). Touch payment for 89 is not listed for either company → treat bus 89 as cash or OKICA.
- The Yomitan village bus (鳳バス) is run by Okinawa Bus: "応募先は沖縄バス株式会社" – https://www.vill.yomitan.okinawa.jp/soshiki/seikatsukankyo/gyomu/doro_kotsu/606.html. Fares "大人 200円" – https://www.vill.yomitan.okinawa.jp/soshiki/seikatsukankyo/gyomu/doro_kotsu/7100.html (updated 2026-09-04). An official village leaflet describes cash only: "①お金を持っている（こども：100円 大人：200円） ②鳳バスに乗ったら … 料金収納箱にお金を入れる" – https://www.vill.yomitan.okinawa.jp/material/files/group/6/42197737.pdf (undated; search copy). Card or IC acceptance for 鳳バス: no official statement found → UNVERIFIED; pay ¥200 in coins.

**Naha Bus (那覇バス)**
- Touch payment only on 95 (from 2024-03-27) and on the high-speed buses 111 and 117 (daiichibus news 2024032701, above; Ryugin 72515 lists "95 … 那覇バス").
- Naha Bus city routes are paid when boarding: "運賃前払い方式のバスではバス乗車時に運賃の支払いが必要になります。那覇バスの下記の系統番号は運賃前払い方式です。系統番号20番未満（10、12を除く） 1 首里牧志線 … 5 識名牧志線 …" (how-to-ride page). Fare "系統番号19番以下の路線（通称「那覇市内線」）は、以下を除き大人280円均一です。" – https://www.kotsu-okinawa.org/index_info1.html.
- So bus 5 (識名牧志線): ¥280 in exact change or OKICA when boarding; no contactless card, no Suica.

**Yonato Bus (よなバス)**
- No operator of that name appears in any official source used for this itinerary; there is no Japanese Wikipedia article for it, and a search for "よなバス" as an Okinawa bus company found nothing → UNVERIFIED / probably a wrong name. The Yomitan village bus is covered under Okinawa Bus above.

**Yanbaru Express Bus (やんばる急行バス)** – https://yanbaru-expressbus.com/about-payment/ (live; page undated)
- Cards: "VISAカード・マスターカード・ジェーシービー（JCB）・アメリカン・エキスプレス（AMEX）・ダイナースクラブ・ディスカバーカード・銀聯カード ※以下のマークのあるクレジットカードでは、タッチ決済もご利用いただけます。" Start: "2020年7月16日以降より、対象のクレジットカードなら端末にかざして決済できます！！" (news item linked from the same site).
- Transit IC: "全国交通系ICカード （Suica、PASMO、ICOCA、Kitaca、TOICA、SUGOCA、manaca、はやかけん、nimoca）※PiTaPaはご利用いただけません" and "※OKICAには対応しておりません。" Also "楽天Edy・WAON・nanaco・ID・JCBプレモカード・QUICKPay".
- QR: PayPay, Alipay (through the PayPay QR code), auPAY (A5).
- Whether debit cards are accepted is not stated. A Mastercard debit card with the contactless mark matches the brand and mark rule; a sentence about cards issued abroad was not found.

**Tokyo Bus TK02 Umikaji Liner** – https://www.tokyobus.jp/okinawa/payment/ (live)
- How: "中ドアから整理券を取ってご乗車ください。クレジットカードを利用される場合は、リーダーにタッチしてご乗車ください。" "降車時は … 乗車時にかざしたクレジットカードをリーダーへタッチした後、降車ください。" "乗車時にタッチを忘れられた場合は現金にてお支払いをお願いします。"
- Methods: "現金、クレジットカード等のタッチ決済、定期券、回数券、沖縄MaaS、ジョルダンフリーパス、旅行会社発券のフリーパスが利用可能です。" No IC card is listed (prefecture table: transit IC "-").
- Brands shown on the page (image "brand2025.png", alt "ご利用いただけるブランド"): contactless mark, VISA, JCB, AMERICAN EXPRESS, Diners Club International, DISCOVER, UnionPay 銀聯. **Mastercard is not among them.** Treat a Mastercard debit card as not usable on TK02 and carry cash. (In 2023 the operator wrote "銀聯、Mastercardのブランドにも順次対応予定です"; UnionPay has since been added, Mastercard has not appeared – https://www.ryugin.co.jp/corporate/news/67883/, 2023-10-12.)
- Start: "これまで現金のみの対応でしたが、2023年10月16日（月）からはクレジットカード（VISA/JCB/Amex/Diners Club/Discover）等のタッチ決済でご利用いただけます。" – http://tokyobus.jp/okinawa/news/news-600

**Cards issued abroad on buses.** No operator page restricts or explicitly allows them. The only official pointer is the Ryukyu Bank release (2025-06-24): "訪日外国人を含む路線バス、船舶利用者の決済の利便性をより高められることとなります。" → implied by the brand rule; not stated in words.

### B3. Places that take cash only (official pages)

- **Peace Memorial Museum, exhibition room** (Itoman): "観 覧 料 大人（個人300円、団体240円）※１ お支払いは現金のみ" – https://www.peace-museum.okinawa.jp/ (live).
- **Zakimi Soba** (Yomitan): "支払い方法：現金、PayPay" – https://zakimisoba.com/shop/ (live). For this traveller, who cannot use PayPay, that means cash.
- **Jack's Steak House** (Naha): "決済方法：現金のみ。クレジットカード、QRコード決済不可。Cash only. Credit cards and QR code payments are not accepted." – https://steak.co.jp/pages/shisetu (live).
- **Local buses without touch payment** are the largest cash item: on Day 5 the buses 83, 54 and 82 are Ryukyu Bus routes that are not listed for touch payment, and 89 is not listed for either company, so all four are "現金、OKICA" only; the fares in the itinerary add up to ¥2,490 (670 + 490 + 340 + 320 + 670), to be paid in exact change (no change given; only ¥1,000 notes and ¥500/¥100/¥50 coins can be exchanged on board). Day 6 bus 5: ¥280 each way.
- No official page for a shop on Tsuboya street was found that says cash only. The pottery dojo there takes "現金、各種クレジットカード、交通系電子マネー、iD、QUICPay、ApplePay" (C3).

---

## C. Tsuboya pottery street (壺屋やちむん通り)

### C1. What the street is

- **Length and paving, number of shops.** "通りには琉球石灰岩が約400mにわたり敷き詰められ、陶芸工房や直売店、ギャラリーが20件ほど軒を連ねています。" – https://www.okinawastory.jp/spot/1020 (Okinawa Convention & Visitors Bureau; "最終更新日:2026.12.03"). The street association's own shop list has 36 entries, including cafés and galleries (counted on https://tsuboya-yachimun.com/gallery_category/shop/ on 6 Dec 2026).
- **History.** "約300年前、琉球王府が各地に点在していた陶窯をこの地に集めて以来、壺屋は焼物の町としての歴史を歩み続けてきました。" (OCVB, as above). Exact year and the kiln: "壺屋の荒焼のぼり窯は、美里の知花(みさとのちばな)、首里の宝口(しゅりのたからぐち)、那覇の湧田(なはのわくた)の3カ所にあった窯が、1682年王府により那覇の牧志(まきし)に集められ、壺屋(つぼや)と呼ばれるようになった頃、建造された現存する唯一の荒焼窯(アラヤチがま)です。窯は長さ約20m、幅約3mで傾斜地を利用したカマボコ型の粘土造りで" – https://www.okinawastory.jp/spot/30000015 (OCVB; prefecturally designated tangible cultural property "壺屋の荒焼のぼり窯附石牆", i.e. the climbing kiln "南ヌ窯" with its stone wall).
- **Street scene.** "赤瓦屋根の古民家や琉球石灰岩の石畳が続き … 約400メートルにわたり石畳が敷かれた道" – https://tsuboya-yachimun.com/gallery_category/street/ (やちむん通り会). "壺屋は、沖縄戦の戦禍を免れた貴重な地域で、戦後の那覇復興が始まった場所ともいわれています。石畳や古民家、登り窯などには戦前の面影が今も息づき" – https://tsuboya-yachimun.com/ (same site).
- **Layout (from the operators' own map coordinates and OpenStreetMap, read 6 Dec 2026; not from a sentence on an official page).** The museum stands at one end of the lane, at the north-west (Naha city's map coordinate for the museum: 26.21390, 127.69096, https://www.city.naha.okinawa.jp/shisetsu/bunka/1004864/1004867.html; the Naha tourism association gives 26.21389, 127.69089, https://naha-navi.or.jp/sightseeing/tsuboya-pottery-museum). The climbing kiln is next to it (OCVB's coordinate for the 荒焼のぼり窯: 26.21341, 127.69100, i.e. about 55 m south of the museum, https://www.okinawastory.jp/spot/30000015). The lane itself runs about 380 m south-east from there to the Heiwa-dori end (OpenStreetMap way "壺屋やちむん通り", 383 m). The tourism boards place the street itself at 26.21309, 127.69128 (NAHANAVI; this is also the itinerary's map point) and 26.21232, 127.69245 (OCVB). 不羈's "平和通り入口店" (壺屋1-7-10) is at the Heiwa-dori end, by its name. Two OSM point positions (新垣家住宅, 南ヌ窯) contradict the official coordinates and were not used.
- **From the kiln's own guide to the quarter** (https://www.ikutouen.com/tsuboya-walk/, live): "現在、壺屋やちむん通りにはいくつかの登り窯跡が保存されており、その中でも「荒焼登り窯跡」は特に有名です。" "博物館の上階には、壺屋やちむん通りを一望できる展望スペースもあります。" "壺屋は、奇跡的に戦争の被害が少なかったため、石垣に囲まれた昔ながらの路地裏や貴重な文化財が、当時に近い形で残っています。" "お店の窓からは職人さんがろくろを回している様子が垣間見えたり" and "今と昔が感じられる「壺屋」は、グループで巡るよりも1人でマイペースにまわりたい人向けの場所".
- **What can be seen.**
  - 登り南ヌ窯, the old climbing kiln, next to the museum at the north-west end of the lane (position under "Layout" above): listed by OCVB as a sight ("那覇市立壺屋焼物博物館 … や登り南ヌ窯など見どころもいっぱい", OCVB 1020). It is no longer fired ("現存する唯一の荒焼窯"); viewing is from the street; no opening hours or fee are stated on the official pages read.
  - 新垣家住宅, National Important Cultural Property, a potter's house: "新垣家住宅は、那覇市壺屋に所在する陶工の住宅で、1974（昭和49）年まで陶業を営んでいました。 … 登窯は通称「東の窯」（アガリヌカマ）と呼ばれ、全長約23m、幅約4m" "平成14(2002)年12月26日に国指定重要文化財として指定" – https://www.city.naha.okinawa.jp/kankou-bunka/bunkazai/1003531/1003516.html (live). Interior viewing: "金曜日・土曜日・日曜日・祝日（一部を除く） 午後1時から午後5時" → **closed on Thursday 17 Dec**; "所有者が居住する区域は非公開となっています。" The stone walls, red-tile roofs and kiln roof are seen from outside. Access per the page: "ゆいレール安里駅から徒歩約10分、壺屋バス停から徒歩約1分".
  - Working kilns on the street: no official count of kilns still firing was found → UNVERIFIED. Shops keep workshop hours (A16 of report A: つぼや工藝店 9:00–18:30, 南窯 10:00–19:00, 清正陶器工場 9:30–18:00 – https://www.okinawastory.jp/feature/yachimun/sanpo_tsuboya).
- **Access.** "モノレール「牧志駅」から徒歩 約15分" (OCVB 1020); "最寄り駅は、ゆいレール「牧志駅」。駅から歩いて10〜15分ほどで" (street site).
- Shisa: the OCVB and street pages above describe pottery generally; "シーサー" are sold in several shops (不羈, 育陶園, 獅子陶 are on the street association's list).

### C2. Tsuboya Yachimun Museum (那覇市立壺屋焼物博物館)

- **Closed on Thursday 17 Dec 2026 – closed for renovation until spring 2027.** "臨時休館予定期間 令和8年9月1日（火曜日） ～ 令和9年3月31日（水曜地） / リニューアルオープン予定日 令和9年4月1日（木曜日）" – https://www.city.naha.okinawa.jp/shisetsu/bunka/1004864/1004867.html (city page updated 令和8年7月14日; reason: "外壁等の改修工事"). Repeated by OCVB: "那覇市立壺屋焼物博物館（※令和８年９月１日（火） ～ 令和９年３月31 日（水）臨時休館）" (OCVB 1020, updated 2026-12-03).
- **Normal hours (for reference).** "■10 時〜18 時（最終入館は17時30分まで） / 休館日 ■月曜日・年末年始（12月28日から1月4日）" – http://www.edu.city.naha.okinawa.jp/tsuboya/access.html (museum's own page, live).
- **Admission (for reference).** The fee is shown as an image on the museum page; the text gives "那覇市内65歳以上の観覧料は5割引き（175円）になります。" (→ standard ¥350) and "当面の間は大学生以下（各種専門学校等を含む）、児童・生徒・学生については … 観覧料を免除". "常設展観覧料▷一般350円（大学生以下無料）" – https://www.city.naha.okinawa.jp/_res/projects/default_project/_page_/001/004/249/shiminnotomo202307_6.pdf (city newsletter, July 2023; search copy).
- **What it shows.** "古くから沖縄の陶業の中心地として栄えた壺屋の地に建設されたヤチムン（焼物）の博物館です。沖縄・壺屋の焼物に関する資料を収集保管するほか、技術的に関連の深いアジア諸国の焼物なども併せて展示しています。" (city page, as above). "博物館の常設展示室は1階、2階、企画展示室及び図書・講座室は3階" "常設展示 音声ガイド機器 無料貸出" (museum access page).
- Address: 〒902-0065 那覇市壺屋1丁目9番32号, tel. 098-862-3761.

### C3. Hands-on activities on the street or a short walk away (one person, a weekday)

**Fired pottery – cannot be taken home the same day.** All at 育陶園やちむん道場 (壺屋焼窯元育陶園), 那覇市壺屋1-60-2, tel. 098-863-8611, at the museum end of the lane: "カーナビ検索の際は、那覇市立壺屋焼物博物館を検索してください。やちむん通りの入口にあたる場所まで、お越しいただくことができます。" Source for everything in this paragraph: https://www.ikutouen.com/yachimun-dojo/ (live, read 6 Dec 2026). Hours "OPEN 10:00〜13:00／14:00〜17:30" on that page (the shop list on the same site says "OPEN 10:00-17:00"), closed only 1–2 Jan.

| Course | Price (tax in) | Duration | Finished piece |
| --- | --- | --- | --- |
| シーサーづくり (立シーサー or 面 シーサー) | ¥4,400 per piece + postage "県内￥1,000～ 県外￥1,400～" (¥4,950 from 3 Feb 2027) | 約60〜90分 | fired and mailed: "仕上がり：約１〜2ヶ月半後、ご郵送にてお届けとなります" |
| ロクロ (potter's wheel) | ¥4,950 + postage (¥5,500 from 3 Feb 2027) | 約30分～ | same |
| 手びねり (hand-built cup) | ¥4,400 + postage (¥4,950 from 3 Feb 2027) | 約60分～約90分 | same |
| 絵付け with traditional glaze on a bisque 角皿, 茶碗 or カップ | ¥4,400～ + postage | 約60分～約90分 | same ("※体験のみ(焼かずに当日の制作のみ)の場合も … 同価格") |
| "形成のみ" option | ¥3,300 (shisa) / ¥2,530 (wheel; ¥2,750 from 3 Feb 2027); hand-built: ¥3,300 "2027年2月3日より", today's price not stated | – | not fired: "作品は焼かずに、当日の制作のみご希望の方向けのご料金です" |

- Start times: "予約時間：10時〜/11時〜/12時〜 14時〜/15時〜/16時〜".
- Booking: "Q:事前予約をしなくても、体験はできますか？ 当日でも空きがあればご参加は可能ですが、お越しになる前に一度お電話にてご連絡頂き、ご予約をお願い致します。（098-863-8611）". Online booking exists on the page. How far ahead is not stated → UNVERIFIED.
- Payment: "現金、各種クレジットカード、交通系電子マネー、iD、QUICPay、ApplePayのご利用が可能です。（2021年9月現在）".
- **Mailing abroad:** not mentioned; only 県内/県外 postage is listed → UNVERIFIED; would have to be asked by phone. Nothing is taken home the same day except an unfired, unfinished "形成のみ" piece.

**Hand-made shisa, fired later – シーサー工房 不羈 (ふき), 平和通り入口店**, 〒902-0065 那覇市壺屋1-7-10仲村アパート101, tel. 098-863-3283, at the Heiwa-dori end of the lane, "営業時間 AM10:00~PM 7:00". Source: https://holidaynavi.com/shop.php?id=66 (listing site, undated, "予約期間外" shown; not the workshop's own page).
- 手作りシーサー（小）¥3,000 (送料別), 60〜100分; （大）¥5,000, 80〜120分; 手びねり シーサー ¥3,000, 60〜120分; 面シーサー ¥3,000, 60〜100分.
- "※出来上がった作品はその日でお持ち帰りする事が出来ません。(絵付けシーサーは除く) 窯元 シーサー工房で乾燥、窯焼きをしたのちにお客様にお渡し、発送する形になります。"
- Booking: the listing says "体験教室を毎日開いています"; no lead time stated → UNVERIFIED. Mailing abroad: not stated → UNVERIFIED.

**Painting (絵付け / 色付け) – same-day take-home**

1. **シーサー工房 不羈, 色付けシーサー / 色付け 面シーサー**: ¥2,500 (送料別 as listed), 30〜60 min; painting is the exception that goes home the same day ("絵付けシーサーは除く", above). On the lane, at its Heiwa-dori end. Listing source only; same-day booking not stated → UNVERIFIED.
2. **手作り体験工房《てぃあんだー》**, 那覇市松尾1-9-8 1F ("国際通りから徒歩約10秒", "モノレール「県庁前駅」より徒歩約5分"), "OPEN 9:45～18:00【不定休】". Sources: https://shisa-tsukuri.com/menu/ and https://shisa-tsukuri.com/ (own site, live).
   - "シーサー絵付け体験｜当日持ち帰りOK / Sサイズ 1体 1,700円 ※前日までのWEB予約限定価格 / Mサイズ 1体 2,500円〜 / Lサイズ 1体 3,800円〜 / 当日予約はお電話がスムーズです" "所要時間約30分〜（体験枠は１コマ６０分となります）" "お受け取りについて: 絵つけがおわり次第、梱包してお持ち帰りいただけます。"
   - "シーサー作り体験｜当日持ち帰りOK / 1体 通常3,800円 (税込) WEB予約限定価格：3,300円（税込）※前日までのご予約限定" "所要時間約45分〜" "対象年齢10歳～".
   - "空きがある場合は、予約なしでのご来店も可能です。観光シーズンや団体のお客様は、事前予約をおすすめしております。当日予約OK！当日のご予約はお電話がスムーズです。"
   - These are painted plaster/hand-built figures, not Tsuboya-fired pottery, and the shop is on Kokusai-dori at its west (Kenchō-mae) end, not on the lane. The walking time from the lane is not on any official page → UNVERIFIED.
3. **シーサー工房まぶやー**, 那覇市牧志3-6-44宜保ビル (a listing says "壺屋やちむん通りから徒歩1分", https://www.tour.ne.jp/j_optional/919670/; price from a listing: "1500円～", https://mice.okinawastory.jp/contents/contents-all/c-43890/). **Not reliable now:** its own site says "運営店舗(現在改装中)" and "※イベントでの絵付け体験については … ご予約等は受け付けておりません。" – https://www.shi-sa-koubou.com/ (live). Skip unless it has reopened.

### C4. Naha Traditional Arts and Crafts Centre (那覇伝統工芸館, 2F of てんぶす那覇)

- **Location and hours.** "〒900-0013 沖縄県那覇市牧志3丁目2番10号" (on Kokusai-dori; "国際通りの中心"); "2F 伝統工芸体験"; "開館時間 2Fオフィス 9:00～17:30 4Fホール 9:00～22:00"; "休館日 第2・4月曜（※祝祭日の場合は翌平日が休館）、年末年始" – https://tenbusukan.jp/about.html and https://tenbusukan.jp/floorguide.html (live). The footer gives "火曜～日曜 9:00～22:00 / 月曜 9:00～18:00（※祝日を除く）". **Thursday 17 Dec 2026 is not a closed day** (closed days are the 2nd and 4th Mondays).
- **Experiences and prices** (official price chart on https://tenbusukan.jp/craftexperience.html/, read 6 Dec 2026): 琉球ガラス吹き体験 ¥4,800; 堆錦（ついきん）体験 ¥3,500; 首里織: コースター ¥2,200, フラワーベースマット ¥3,300, ブックカバー ¥4,000; 琉球びんがた: コースター ¥1,650, トートバッグ小 ¥2,600, トートバッグ大 ¥4,800, テーブルセンター ¥3,300.
- **Durations** (course names in the page's hidden text): 琉球ガラス体験(10分), 琉球びんがた(30分/60分/90分コース), 首里織(コースター30分/マット60分/90分), 堆錦体験(60分). "手ぶらでOK！" "初心者歓迎！" (price chart). Whether pieces go home the same day is not stated on the official page (a 2025 guide says yes for weaving and bingata) → UNVERIFIED.
- **No pottery at present.** "壺屋焼（ロクロ） … ※現在、壺屋焼体験は販売を停止しております。" (hidden text on the same page); the visible price chart has four crafts, none of them pottery.
- **Booking.** "現在、予約システムがエラーの為一時停止しております。ご予約に関するお問合せはメール（ask@dxfishery.co.jp）もしくはお電話（098-868-7810）にてお願いいたします。" Lead time is not stated → UNVERIFIED; call. Experience counter hours are not stated on the official page (a guide of Jan 2025 says "体験：10時〜16時", https://www.smartmagazine.jp/okinawa/article/sight/29533/) → UNVERIFIED.
- It is on Kokusai-dori, not on the lane; the walk from the lane is not on an official page → UNVERIFIED.

### C5. Recommendation for 11:10–11:50/12:00 on Thursday 17 Dec

**A hands-on session does not fit; skip it on the lane.**
- Pottery at 育陶園 needs 60–90 minutes at fixed starts (10:00, 11:00, 12:00…); the 11:00 start is gone on arrival at 11:10 and the piece is mailed 1–2½ months later.
- The shortest same-day item anywhere near is 30–60 minutes of painting (不羈 ¥2,500; てぃあんだー ¥1,700–), which would use up the whole window and leave no time for the lane. The Crafts Centre needs a phone booking and is off the lane.
- The museum is closed until 31 March 2027 and 新垣家住宅 opens only Friday to Sunday afternoons, so on a Thursday the lane is a walk with shops and two kilns seen from outside.

**Suggested 40–50 minutes.** The lane runs from the museum (north-west end) to Heiwa-dori (south-east end). From the 安里 bus stop (OSM position 26.2179, 127.6931) the museum end is the nearer one: about 490 m in a straight line, against about 650 m to the Heiwa-dori end (my calculations; the itinerary allows ten minutes for the walk, which was not re-checked here).
1. 11:10–11:17 – the museum end: 登り南ヌ窯 from the street (about 55 m from the museum), 新垣家住宅 from the street (stone walls, red-tile roofs, the roof of the "東の窯" kiln; house shut on Thursdays), the shut museum, 育陶園's dojo.
2. 11:17–11:42 – walk south-east along the roughly 380–400 m of limestone paving at an easy pace, with two or three short shop stops. Official hours: 育陶園 本店 and Kamany "OPEN 10:00-18:00" (壺屋1-22-33), guma guwa "OPEN 10:00-18:00" (壺屋1-16-21), Etha "OPEN 11:00-18:00" (https://www.ikutouen.com/yachimun-dojo/ and /tsuboya-walk/); 南窯 10:00–19:00 and つぼや工藝店 9:00–18:30 (OCVB, A16 of report A). nan*ne is "定休日：毎週木曜日" (育陶園 page), so it is shut that day. Buy the cup or shisa here.
3. About 11:45 – turn north for the 12:00 lunch at 金月そば. From the itinerary's own lane point (26.21309, 127.69128, in the north-west half of the lane) that walk is 0.65 km and 9 minutes (VERIFICATION.md, Day 6 step 4). From the museum end it is about 490 m in a straight line, from the Heiwa-dori end about 770 m (my calculations). The Heiwa-dori end (不羈 and 育陶園's "壺屋のいりぐち", 壺屋1-8-2, "OPEN 10:00-17:45") is therefore about 240 m beyond the turning point, each way: leave it out unless the lane is covered quickly.

**If a same-day painted shisa matters more than a long walk:** paint a small shisa at てぃあんだー during the 15:15–16:50 souvenir hour instead. It is at 松尾1-9-8, at the Kenchō-mae end of Kokusai-dori where the walk back from the shrine ends; open 9:45–18:00, about 30 minutes, ¥1,700 for size S (web price, booked by the previous day; same-day by phone; walk-ins "空きがある場合は" accepted), taken home at once.

---

## Corrections this implies for the itinerary

1. **"IC cards and contactless cards work on the monorail, the Yanbaru Express Bus and the city buses" (Good to know → Money) and "Buses take cash, IC cards and contactless cards" (Day 5, step 1).** Wrong for the city buses used. Contactless cards work only on buses 20, 28, 29, 95, 111, 117, 120, 152 and 228. **Buses 5, 82, 83, 54 and 89 take cash or OKICA only.** "IC cards" on these buses means OKICA; Suica and PASMO are not accepted.
2. **Day 5 and Day 6 need coins and ¥1,000 notes:** about ¥2,490 of exact bus fares on Wednesday (670 + 490 + 340 + 320 + 670) and ¥560 on Thursday (two × ¥280, paid when boarding). No change is given; notes above ¥1,000 cannot be exchanged on board.
3. **"you pay the driver when you get off"** holds for buses 29, 28, 82, 83, 54 and 89. Bus 5 is paid when boarding (flat ¥280).
4. **Day 4 Plan B (TK02):** the official brand list has no Mastercard; a Mastercard debit card should be assumed not to work. Pay cash (¥470 per ride in the itinerary), and remember to tap at boarding if a card is used, otherwise cash.
5. **Day 4 buses 28 and 29:** contactless cards work on both companies' vehicles (Okinawa Bus since 27 Mar 2024, Ryukyu Bus since 1 Aug 2026), with a tap at boarding and again at alighting; some vehicles lack it, so keep cash as backup.
6. **Zakimi Soba "cash or PayPay"** means cash for this traveller: a PayPay account needs a Japanese phone number, and PayPay's help pages say cards issued abroad "登録できない場合があります".
7. **Day 6, Tsuboya:** add that the pottery museum is closed until 31 March 2027 (renovation), that 新垣家住宅 can be entered only Friday to Sunday afternoons, and that no pottery session fits the slot. The lane runs from the museum end (with the old kiln next to it) towards Heiwa-dori, so start there and turn north for lunch from about the middle.

## Not verified

- Whether a short-term travel eSIM with a Japanese +81 number passes PayPay's SMS check.
- Conditions for opening a PayPay Bank account as a non-resident.
- Whether "よなバス" exists as an operator (no official trace).
- Whether the 鳳バス takes cards or OKICA.
- Any operator statement, in words, that cards issued outside Japan are accepted on Yui Rail or the buses (none restricts them).
- Apple Pay / Google Wallet rules for the traveller's card (issuer-dependent; Apple's and Google's pages were not read).
- Mailing fired pottery abroad (育陶園, 不羈), booking lead times there, the experience-counter hours of the Crafts Centre, the ten-minute walk from the 安里 stop to the lane, and walking times between the lane, てんぶす那覇 and てぃあんだー (only straight-line distances were calculated).
- The 2025 "reports" about PayPay accepting overseas-issued cards: no official trace found.
