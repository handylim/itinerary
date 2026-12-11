# -*- coding: utf-8 -*-
# 12 Dec 2026: swipe between the photos of a card on a phone; one plan at a time for a day with two plans; how to say the bus signs;
# the chat copy keeps its size (the names of the icon buttons and the phrase sections of the steps are written by the page script there).
import ast, runpy, json, os
def patch(path, pairs):
    t = open(path, encoding='utf-8').read()
    for old, new in pairs:
        assert t.count(old) == 1, (path, old[:70], t.count(old)); t = t.replace(old, new)
    if path.endswith('.py'): ast.parse(t)
    open(path, 'w', encoding='utf-8').write(t)

# ---------------------------------------------------------------- the template of the picture guide
G = 'page_gallery.html'
CSS = r'''/* a day with two plans shows one at a time: this switch chooses which */
.pbar{display:flex;flex-wrap:wrap;align-items:center;gap:6px;margin:12px 0 2px;font-size:.78rem;color:var(--muted-foreground)}
.pbar>span{flex:1 1 100%}
.pbar button{flex:1 1 0;font:inherit;font-size:.82rem;line-height:1.15;padding:7px 10px;min-height:44px;border-radius:12px;border:1px solid var(--border);background:var(--card);color:var(--muted-foreground);cursor:pointer;text-align:left}
.pbar button[aria-pressed="true"]{background:var(--foreground);color:var(--background);border-color:transparent}
.pbar[hidden]{display:none!important}
.rno small{display:block;font-size:.62rem;font-weight:500;line-height:1.1;margin-top:2px}
.rdest .say{display:block;margin:2px 0 0}
/* phones: the photos of a card are a strip to swipe with a finger, one at a time, the next one showing at the right edge; a tap still enlarges */
@media (max-width:640px){
.pics{display:flex;overflow-x:auto;overflow-y:hidden;scroll-snap-type:x mandatory;gap:6px;scrollbar-width:none;-webkit-overflow-scrolling:touch;overscroll-behavior-x:contain}
.pics::-webkit-scrollbar{display:none}
.pics.two,.pics.three{display:flex}
.pics.two .pic:nth-child(2){display:block}
.pics.two .pic:first-child::after,.pics.three .pic:first-child::after{display:block}
.pics .pic{flex:0 0 86%;height:100%;scroll-snap-align:start}
.pics::after{content:'';flex:0 0 8%}
.pics .pic img{height:100%}
.ph{position:relative;flex:0 0 auto}
.dots{position:absolute;left:0;right:0;bottom:7px;display:flex;justify-content:center;gap:5px;pointer-events:none}
.dots i{width:7px;height:7px;border-radius:50%;background:rgba(255,255,255,.5);box-shadow:0 0 3px rgba(0,0,0,.45)}
.dots i.on{background:#fff}
}
@media (min-width:641px){.pics.three{display:grid;grid-template-columns:1.4fr 1fr 1fr;grid-template-rows:100%;gap:2px}.pics.three .pic:first-child::after{display:none}.dots{display:none}}'''
JS_SHOW_OLD = """var bar=document.querySelector('.tabs'),tabs=[].slice.call(bar.querySelectorAll('button')),secs=[].slice.call(document.querySelectorAll('.day'));
function show(f){for(var i=0;i<secs.length;i++){secs[i].hidden=!(f==='all'||secs[i].getAttribute('data-day')===f);}for(var j=0;j<tabs.length;j++){tabs[j].setAttribute('aria-pressed',tabs[j].getAttribute('data-f')===f?'true':'false');}}
function pick(t){show(t.getAttribute('data-f'));try{bar.scrollLeft=t.offsetLeft-(bar.clientWidth-t.offsetWidth)/2;}catch(e){}}
tabs.forEach(function(t){t.addEventListener('click',function(){pick(t);});});"""
JS_SHOW_NEW = """var bar=document.querySelector('.tabs'),tabs=[].slice.call(bar.querySelectorAll('button')),secs=[].slice.call(document.querySelectorAll('.day')),pbars=[].slice.call(document.querySelectorAll('.pbar')),plan={};
function show(f){for(var i=0;i<secs.length;i++){var d=secs[i].getAttribute('data-day');secs[i].hidden=!(f==='all'||d===f)||(secs[i].getAttribute('data-plan')==='b'&&plan[d]!=='b');}   /* a day with two plans shows the chosen one only */
  for(var j=0;j<tabs.length;j++){tabs[j].setAttribute('aria-pressed',tabs[j].getAttribute('data-f')===f?'true':'false');}
  for(var k=0;k<pbars.length;k++){pbars[k].hidden=!(f==='all'||pbars[k].getAttribute('data-day')===f);}}
function pick(t){show(t.getAttribute('data-f'));try{bar.scrollLeft=t.offsetLeft-(bar.clientWidth-t.offsetWidth)/2;}catch(e){}}
tabs.forEach(function(t){t.addEventListener('click',function(){pick(t);});});
pbars.forEach(function(b){b.querySelectorAll('button').forEach(function(x){x.addEventListener('click',function(){plan[b.getAttribute('data-day')]=x.getAttribute('data-p');[].forEach.call(b.querySelectorAll('button'),function(y){y.setAttribute('aria-pressed',y===x?'true':'false');});var f=(tabs.filter(function(t){return t.getAttribute('aria-pressed')==='true';})[0]||tabs[0]).getAttribute('data-f');show(f);if(b.scrollIntoView)b.scrollIntoView({block:'nearest'});});});});
/* the photos of a card: on a phone a strip to swipe; the dots say which photo is in view, and a swipe does not count as a tap */
(function(){function strip(p){var n=p.querySelectorAll('.pic').length;if(n<2||p.parentNode.classList.contains('ph'))return;var w=document.createElement('div');w.className='ph';p.parentNode.insertBefore(w,p);w.appendChild(p);var d=document.createElement('div');d.className='dots';for(var i=0;i<n;i++)d.appendChild(document.createElement('i'));w.appendChild(d);var t=0;
  function up(){t=0;var f=p.querySelector('.pic'),i=Math.min(d.children.length-1,Math.round(p.scrollLeft/(f.offsetWidth+6))),L=d.children;for(var k=0;k<L.length;k++)L[k].className=k===i?'on':'';}
  p.addEventListener('scroll',function(){if(!t)t=requestAnimationFrame(up);});up();}
  document.querySelectorAll('.pics').forEach(strip);
  var sx=0,sy=0;document.addEventListener('pointerdown',function(e){sx=e.clientX;sy=e.clientY;},true);
  document.addEventListener('click',function(e){var c=e.target.closest?e.target.closest('.pic'):null;if(!c)return;if(Math.abs(e.clientX-sx)>12||Math.abs(e.clientY-sy)>12){e.stopPropagation();e.preventDefault();}},true);
})();"""
patch(G, [("@media (max-width:380px){.pics.two{grid-template-columns:1fr}.pics.two .pic:nth-child(2){display:none}}", CSS), (JS_SHOW_OLD, JS_SHOW_NEW)])

# ---------------------------------------------------------------- the generator
I = 'itinerary.py'
patch(I, [
# how to say what is written in Japanese on a ride card
("""def ride_label(r):""",
 """SAY = {   # how to say the destination sign, in Latin letters as the phrasebook spells them: for the driver, the information desk or a passer-by
    '運天港': 'Unten-koo', '那覇空港': 'Naha Kuukoo', '首里': '', '読谷バスターミナル': 'Yomitan Basu Taaminaru',
    '那覇バスターミナル': 'Naha Basu Taaminaru', '琉球ホテル＆リゾート名城ビーチ': 'Ryukyu Hoteru and Risooto Nashiro Biichi',
    '国際通り入口': 'Kokusai-doori Iriguchi', '玉泉洞前': 'Gyokusendoo-mae', '玉泉洞前（東風平経由）': 'Gyokusendoo-mae, Kokuba-doo keiyu',
    '平和祈念堂入口': 'Heiwa Kinen-doo Iriguchi', 'ひめゆりの塔前': 'Himeyuri no Too-mae', '糸満バスターミナル': 'Itoman Basu Taaminaru',
    '新川営業所': 'Shinkawa Eigyoosho', '三重城': '', 'アウトレットモールあしびなー': 'Autooretto Mooru Ashibinaa',
    '瀬長島ホテル ウミカジテラス': 'Senagajima Hoteru Umikaji Terasu'}
NSAY = {'ゆいレール': 'yui reeru', 'やんばる急行バス': 'yanbaru kyuukoo basu'}          # how to say the name on the badge of a ride card
for _d in DAYS:
    for _s in _d['steps'] + _d.get('planb', {}).get('steps', []):
        for _r in (rides(_s) if len(_s) > 12 and _s[12] else []):
            _r['say'] = SAY[_r['dest']]
            _r['nsay'] = NSAY.get(_r['no'], '')


def ride_label(r):"""),
# the card of the picture guide
("        per = min(2, -(-len(photos(s)) // max(1, len(same))))                        # so that each of them shows its own photo",
 "        per = min(3, -(-len(photos(s)) // max(1, len(same))))                        # so that each of them shows its own photo"),
("        for i, p in enumerate(ph[:2]):", "        for i, p in enumerate(ph[:3]):"),
("for p in ph[:2]))\n        if s[11] == 'condo':", "for p in ph[:3]))\n        if s[11] == 'condo':"),
("        return (('<article class=\"place %s\" data-day=\"%d\">\\n  <div class=\"pics%s\">%s</div>\\n  <div class=\"body\">\\n    <p class=\"meta\"><span class=\"n\">%d</span><span class=\"tm\">%s</span><span class=\"how\">%s</span></p>\\n'\n                 '    %s\\n    ') % (cls, di, ' two' if len(ph) > 1 and s[11] != 'condo' else '', pics, j + 1, esc(s[3]), esc(how), title)",
 "        multi = (' ' + ('three' if len(ph) > 2 else 'two')) if len(ph) > 1 and s[11] != 'condo' else ''\n        return (('<article class=\"place %s\"%s>\\n  <div class=\"pics%s\">%s</div>\\n  <div class=\"body\">\\n    <p class=\"meta\"><span class=\"n\">%d</span><span class=\"tm\">%s</span><span class=\"how\">%s</span></p>\\n'\n                 '    %s\\n    ') % (cls, '' if chat else ' data-day=\"%d\"' % di, multi, pics, j + 1, esc(s[3]), esc(how), title)"),
("            sections.append('<section class=\"day %s\" data-day=\"%d\" data-plan=\"%s\">\\n%s<div class=\"grid\">\\n%s</div>\\n</section>\\n' % ('planb' if plan == 'b' else '', di, plan, head, body))",
 "            bar_ = planbar(d, di) if (plan == 'a' and d.get('planb')) else ''      # a day with two plans: the switch that shows one of them\n            sections.append('%s<section class=\"day %s\" data-day=\"%d\" data-plan=\"%s\">\\n%s<div class=\"grid\">\\n%s</div>\\n</section>\\n' % (bar_, 'planb' if plan == 'b' else '', di, plan, head, body))"),
("def gallery(chat):", """def planbar(d, di):
    \"\"\"The switch of a day that has two plans: one of them is shown at a time (the page script remembers which).\"\"\"
    pa, pb = plabels(d)
    return ('<div class="pbar" data-day="%d"><span>%s has two plans: pick one.</span><button type="button" data-p="a" aria-pressed="true">%s</button>'
            '<button type="button" data-p="b" aria-pressed="false">%s</button></div>\\n') % (di, esc(d['date']), esc(pa), esc(pb))


def gallery(chat):"""),
# the ride card: how to say the sign, and how to say the name of the bus or the monorail
("""        out += ('<div class="ride"><span class="rno">%s</span><span class="rdest"><b>%s</b><span>%s</span>%s</span>'
                '<span class="rl"><b>%s</b> %s %s → <b>%s</b> %s %s · %s</span>%s%s</div>\\n') % (
            esc(r['no']), esc(r['dest']), esc(r['dest_en']), via, esc(r['board']), esc(r['board_en']), esc(r['dep']), esc(r['alight']), esc(r['alight_en']), esc(r['arr']), esc(r['fare']),""",
 """        say = r.get('say') or ''
        out += ('<div class="ride"><span class="rno">%s%s</span><span class="rdest"><b>%s</b><span>%s</span>%s%s</span>'
                '<span class="rl"><b>%s</b> %s %s → <b>%s</b> %s %s · %s</span>%s%s</div>\\n') % (
            esc(r['no']), ('<small>%s</small>' % esc(r['nsay'])) if r.get('nsay') else '', esc(r['dest']), esc(r['dest_en']), via,
            ('<i class="say">say: %s</i>' % esc(say)) if say else '', esc(r['board']), esc(r['board_en']), esc(r['dep']), esc(r['alight']), esc(r['alight_en']), esc(r['arr']), esc(r['fare']),"""),
# the plain-text line of a ride (Markdown, KML)
("""        ride_label(r), r['dest'], r['dest_en'], (', via ' + r['via']) if r.get('via') else '', r['board'], r['board_en'], r['dep'], r['alight'], r['alight_en'], r['arr'], r['fare'], pay_text(r))""",
 """        ride_label(r), r['dest'], (('say: ' + r['say'] + ', ') if r.get('say') else '') + r['dest_en'], (', via ' + r['via']) if r.get('via') else '', r['board'], r['board_en'], r['dep'], r['alight'], r['alight_en'], r['arr'], r['fare'], pay_text(r))"""),
# the page script: the chat page leaves out what the script writes itself
("  function icon(b){b.innerHTML=b.classList.contains('cp')?IC.copy:IC.nav;}",
 "  function icon(b){b.innerHTML=b.classList.contains('cp')?IC.copy:IC.nav;if(!b.getAttribute('aria-label'))b.setAttribute('aria-label',b.classList.contains('cp')?'Copy the name':'Directions from where you are');}   /* the chat page leaves the names of the two buttons to the script */"),
("    tgFill:function(el,s){if(!el)return;var t=s&&s.length>14?s[14]:null;if(!t){el.hidden=true;el.innerHTML='';return;}el.innerHTML=this.tgHTML(t);el.hidden=false;}\n  };",
 """    tgFill:function(el,s){if(!el)return;var t=s&&s.length>14?s[14]:null;if(!t){el.hidden=true;el.innerHTML='';return;}el.innerHTML=this.tgHTML(t);el.hidden=false;}
  };
  /* the chat page writes no phrase section per step by hand: each card of a step that has phrases gets its shell here, from the step's key */
  if(document.querySelectorAll){[].forEach.call(document.querySelectorAll('section.day'),function(sec){var k0='d'+sec.getAttribute('data-day')+(sec.getAttribute('data-plan')||'a');[].forEach.call(sec.querySelectorAll('article.place'),function(c,j){
    if(c.querySelector('details.phr')||!window.PHR||!PHR.s||!PHR.s[k0+j])return;var d=document.createElement('details');d.className='phr';d.setAttribute('data-k',k0+j);var b=c.querySelector('.body'),a=c.querySelector('.tip')||c.querySelector('.tg')||c.querySelector('.rides')||c.querySelector('.txt');
    if(b)b.insertBefore(d,a?a.nextSibling:null);});});}"""),
# the chat copy: three savings that change nothing for the reader
("        out = out.replace(' target=\"_blank\" rel=\"noopener\"', ' target=\"_blank\"').replace('<button type=\"button\" ', '<button ')",
 "        out = out.replace(' target=\"_blank\" rel=\"noopener\"', ' target=\"_blank\"').replace('<button type=\"button\" ', '<button ')\n        # the names of the icon buttons and the day of each card are written back by the page script (the cards sit inside their day's section anyway)\n        out = out.replace(' aria-label=\"Directions from where you are\"', '').replace(' aria-label=\"Copy the name\"', '').replace(' class=\"cp ib\" aria-label=\"Copy the name\"', ' class=\"cp ib\"')\n        for _n in range(1, 10):\n            out = out.replace('<article class=\"place planb\" data-day=\"%d\">' % _n, '<article class=\"place planb\">').replace('<article class=\"place \" data-day=\"%d\">' % _n, '<article class=\"place \">')"""),
])
# the ride card of the map pages
patch('page_live.html', [("return '<div class=\"rides\">'+r.map(function(x){return '<div class=\"ride\"><span class=\"rno\">'+esc(x.no)+'</span><span class=\"rdest\"><b>'+esc(x.dest)+'</b><span>'+esc(x.dest_en)+'</span>'+(x.via?'<i>'+esc(x.via)+'</i>':'')+'</span>'",
 "return '<div class=\"rides\">'+r.map(function(x){return '<div class=\"ride\"><span class=\"rno\">'+esc(x.no)+(x.nsay?'<small>'+esc(x.nsay)+'</small>':'')+'</span><span class=\"rdest\"><b>'+esc(x.dest)+'</b><span>'+esc(x.dest_en)+'</span>'+(x.via?'<i>'+esc(x.via)+'</i>':'')+(x.say?'<i class=\"say\">say: '+esc(x.say)+'</i>':'')+'</span>'")])
print('patched: template, generator, live page')
