#!/usr/bin/env python3
"""Renders the Markdown notes of this repository as web pages for the website (https://handylim.github.io/itinerary/).

    python3 tools/md2html.py <site folder>          (needs the package "markdown":  pip install 'markdown>=3.6,<4')

The workflow that publishes the website (.github/workflows/pages.yml) runs this on the staged copy of the site, so the pages
are always made from the notes as they are in that commit. Each note of PAGES that exists there is rendered beside its source,
under the page name given: the plan as text cannot be called okinawa-itinerary.html, which is the map page with built-in maps.
A link from one note to another (.md) goes to the rendered page; every other relative link keeps working, because the page lies
in the same folder as its source. Added on 12 Dec 2026: the traveller asked to read the notes as proper web pages on the phone."""
import html
import os
import re
import sys

import markdown

THINGS = 'THINGS-TO-REMEMBER.html'
PLAN = 'okinawa-itinerary-text.html'
TRIP_BAR = [('../index.html', 'Start'), ('okinawa-places.html', 'Picture guide'), ('okinawa-itinerary-live.html', 'Live map'),
            (THINGS, 'Remember'), (PLAN, 'The plan as text'), ('README.html', 'Notes'), ('VERIFICATION.html', 'What was checked')]
CITY_BAR = [('../index.html', 'Start'), ('okinawa-city-center.html', 'The maps'), ('naha-city-center-map.html', 'Map images')]
PAGES = [   # (the note, under the site folder; the page written beside it; the bar of the page, with links from the same folder)
    ('okinawa-trip/THINGS-TO-REMEMBER.md', THINGS, TRIP_BAR),
    ('okinawa-trip/okinawa-itinerary.md', PLAN, TRIP_BAR),
    ('okinawa-trip/README.md', 'README.html', TRIP_BAR),
    ('okinawa-trip/VERIFICATION.md', 'VERIFICATION.html', TRIP_BAR),
    ('okinawa/README.md', 'README.html', CITY_BAR),
]
TWINS = {'THINGS-TO-REMEMBER.md': THINGS, 'okinawa-itinerary.md': PLAN, 'README.md': 'README.html', 'VERIFICATION.md': 'VERIFICATION.html'}
NAMES = {'THINGS-TO-REMEMBER.md': 'What to remember, day by day', 'okinawa-itinerary.md': 'the plan as text',
         'README.md': 'the notes', 'VERIFICATION.md': 'what was checked'}

CSS = """
:root{color-scheme:light dark;--bg:#ffffff;--fg:#1a1c21;--mut:#5f6672;--line:#dfe2e7;--soft:#f1f2f4}
@media (prefers-color-scheme:dark){:root{--bg:#14161a;--fg:#eceef1;--mut:#a3a9b3;--line:#343943;--soft:#1d2026}}
*{box-sizing:border-box}
html{scroll-padding-top:76px;-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--fg);font:16px/1.55 system-ui,-apple-system,"Segoe UI",Roboto,"Hiragino Sans","Noto Sans JP",sans-serif}
.bar{position:sticky;top:0;z-index:5;background:var(--bg);border-bottom:1px solid var(--line);padding:6px 10px;padding-left:max(10px,env(safe-area-inset-left));padding-right:max(10px,env(safe-area-inset-right))}
.bar nav{display:flex;gap:6px;overflow-x:auto;scrollbar-width:none;max-width:800px;margin:0 auto}
.bar nav::-webkit-scrollbar{display:none}
.bar a{flex:none;display:flex;align-items:center;min-height:40px;padding:4px 12px;border:1px solid var(--line);border-radius:999px;color:var(--fg);text-decoration:none;font-size:.84rem;white-space:nowrap}
.bar a[aria-current=page]{background:var(--fg);color:var(--bg);border-color:transparent}
h1,h2,h3,h4,h5,h6,p,li,footer{overflow-wrap:anywhere}   /* a long path or address in a sentence wraps instead of pushing the page sideways; table cells keep whole words and scroll in their box */
main{max-width:800px;margin:0 auto;padding:14px 14px calc(24px + env(safe-area-inset-bottom))}
h1{font-size:1.45rem;line-height:1.25;margin:.25em 0 .6em}
h2{font-size:1.22rem;line-height:1.3;margin:1.9em 0 .5em}
h3{font-size:1.02rem;line-height:1.35;margin:1.6em 0 .4em}
h4,h5,h6{font-size:.95rem;margin:1.4em 0 .3em}
p,li,td,th{font-size:.94rem}
p{margin:.65em 0}
ul,ol{padding-left:1.35em;margin:.5em 0}
li{margin:.35em 0}
li>p{margin:.3em 0}
a{color:inherit;text-underline-offset:2px}
blockquote{margin:1em 0;padding:9px 13px;border-left:3px solid var(--fg);background:var(--soft);border-radius:0 10px 10px 0}
blockquote p{margin:0;font-size:1.2rem;font-weight:600;line-height:1.45}
code{font:.88em ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;background:var(--soft);padding:1px 4px;border-radius:4px}
pre{background:var(--soft);padding:10px 12px;border-radius:8px;overflow-x:auto;white-space:pre-wrap}
pre code{background:none;padding:0}
hr{border:0;border-top:1px solid var(--line);margin:1.9em 0}
.tbl{overflow-x:auto;margin:1em 0;-webkit-overflow-scrolling:touch}
.tbl.wide::before{content:"Scrolls sideways";display:block;font-size:.7rem;color:var(--mut);margin:0 0 3px}
table{border-collapse:collapse;min-width:100%;font-size:.85rem;line-height:1.4}
th,td{border:1px solid var(--line);padding:6px 9px;text-align:left;vertical-align:top}
th{background:var(--soft);font-weight:600}
.toc{margin:0 0 1.3em;padding:8px 12px;border:1px solid var(--line);border-radius:12px;font-size:.9rem}
.toc summary{cursor:pointer;font-weight:600;min-height:32px}
.toc ul{margin:.4em 0;padding-left:1.2em}
footer{max-width:800px;margin:0 auto;padding:0 14px calc(20px + env(safe-area-inset-bottom));color:var(--mut);font-size:.8rem}
footer a{color:inherit}
"""

JS = """
(function(){var bar=document.querySelector('.bar nav'),cur=bar&&bar.querySelector('[aria-current=page]');
if(bar&&cur)try{bar.scrollLeft=cur.offsetLeft-(bar.clientWidth-cur.offsetWidth)/2;}catch(e){}
function marks(){document.querySelectorAll('.tbl').forEach(function(b){b.classList.toggle('wide',b.scrollWidth>b.clientWidth+2);});}
marks();window.addEventListener('resize',marks);window.addEventListener('load',marks);})();
"""

PAGE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="theme-color" content="#1b1f24">
<title>@@TITLE@@</title>
<style>
@@CSS@@
</style>
</head>
<body>
<header class="bar"><nav aria-label="Pages">@@BAR@@</nav></header>
<main>
@@BODY@@
</main>
<footer>@@FOOTER@@</footer>
<script>
@@JS@@
</script>
</body>
</html>
"""


def render(text):
    """The note as the body of a page, and its contents (the second-level headings)."""
    md = markdown.Markdown(extensions=['tables', 'fenced_code', 'sane_lists', 'toc'],
                           extension_configs={'toc': {'toc_depth': '2-2', 'permalink': False}})
    body = md.convert(text)
    for note, page in TWINS.items():                                     # a link to a note goes to its page
        body = body.replace('href="%s"' % note, 'href="%s"' % page)
    body = re.sub(r'<a href="(https?://[^"]+)">', r'<a href="\1" target="_blank" rel="noopener">', body)   # other sites open beside
    body = body.replace('<table>', '<div class="tbl"><table>').replace('</table>', '</table></div>')     # a wide table scrolls in its own box
    return body, md.toc


def main(root):
    done = []
    for note, page, bar in PAGES:
        src = os.path.join(root, note)
        if not os.path.exists(src):
            continue
        text = open(src, encoding='utf-8').read()
        body, toc = render(text)
        m = re.search(r'<h1[^>]*>(.*?)</h1>', body, flags=re.S)
        title = html.unescape(re.sub(r'<[^>]+>', '', m.group(1))) if m else os.path.basename(note)
        links = ''.join('<a href="%s"%s>%s</a>' % (href, ' aria-current="page"' if href == page else '', html.escape(label)) for href, label in bar)
        contents = ('<details class="toc"><summary>Contents</summary>%s</details>\n' % toc) if toc.count('<li') >= 3 else ''
        footer = ('Rendered from <code>%s</code> in the repository. <a href="%s">Plain-text version</a> · <a href="%s">Start page</a>'
                  % (html.escape(os.path.basename(note)), html.escape(os.path.basename(note)), html.escape(bar[0][0])))
        out = (PAGE.replace('@@TITLE@@', html.escape(title)).replace('@@CSS@@', CSS.strip()).replace('@@JS@@', JS.strip())
               .replace('@@BAR@@', links).replace('@@BODY@@', contents + body).replace('@@FOOTER@@', footer))
        with open(os.path.join(root, os.path.dirname(note), page), 'w', encoding='utf-8') as fh:
            fh.write(out)
        done.append('%s -> %s (%d tables, %d headings in the contents)' % (note, page, body.count('<table>'), toc.count('<li>')))
    if not done:
        sys.exit('no note of the list was found under %s' % root)
    print('\n'.join(done))


if __name__ == '__main__':
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
