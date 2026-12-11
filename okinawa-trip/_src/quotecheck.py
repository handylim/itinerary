#!/usr/bin/env python3
"""Checks that every quote of the research reports N*.md (the guide's notes of 11 Dec 2026) stands on the page it names.

    python3 quotecheck.py [N1 N3 ...]        (default: every N*.md in research/verify)

Each URL is fetched once and kept under research/tools/qcache; the page is reduced to its text, and the quote is looked for with all
whitespace removed, so a line break inside the sentence cannot fail it (then in a normalised form, for pages that mix full-width
and half-width signs). The result goes to research/verify/N_quotes.json, which verify.py reads: a row of a report may back a fact in
tourguide.py only when its quote was found on its page. One page a second: these are the servers of public bodies and operators."""
import glob
import hashlib
import html
import json
import os
import re
import subprocess
import sys
import tempfile
import time
import unicodedata
import urllib.parse
import urllib.request

SRC = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(SRC, 'research')
CACHE = os.path.join(RES, 'tools', 'qcache')
OUT = os.path.join(RES, 'verify', 'N_quotes.json')
UA = 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Safari/605.1.15'


def fetch(url):
    os.makedirs(CACHE, exist_ok=True)
    fn = os.path.join(CACHE, hashlib.sha1(url.encode()).hexdigest() + '.html')
    if os.path.exists(fn) and os.path.getsize(fn) > 200:
        return open(fn, 'rb').read(), None
    url = urllib.parse.quote(url, safe=":/?&=%#+,;@~!$'()*[]")            # a Japanese page name in the address
    req = urllib.request.Request(url, headers={'User-Agent': UA, 'Accept-Language': 'ja,en;q=0.8',
                                               'Accept': 'text/html,application/xhtml+xml,*/*;q=0.8'})
    try:
        with urllib.request.urlopen(req, timeout=40) as r:
            data = r.read()
    except Exception as e:  # noqa: BLE001
        return None, str(e)[:120]
    open(fn, 'wb').write(data)
    time.sleep(1.0)
    return data, None


def pdf_text(data):
    """The text of a PDF through macOS PDFKit (JavaScript for Automation); '' when that fails."""
    with tempfile.NamedTemporaryFile('wb', suffix='.pdf', delete=False) as fh:
        fh.write(data)
        name = fh.name
    try:
        r = subprocess.run(['osascript', '-l', 'JavaScript', '-e',
                            'ObjC.import("PDFKit"); var d=$.PDFDocument.alloc.initWithURL($.NSURL.fileURLWithPath("%s")); d.string.js' % name],
                           capture_output=True, text=True, timeout=60)
        return r.stdout if r.returncode == 0 else ''
    except Exception:  # noqa: BLE001
        return ''
    finally:
        os.unlink(name)


def to_text(data):
    if data[:5] == b'%PDF-':
        return re.sub(r'\s+', '', pdf_text(data))
    m = re.search(rb'charset=["\']?([A-Za-z0-9_\-]+)', data[:6000])
    encs = ([m.group(1).decode('ascii', 'ignore')] if m else []) + ['utf-8', 'shift_jis', 'euc-jp', 'cp932']
    t = ''
    for e in encs:
        try:
            t = data.decode(e)
        except Exception:  # noqa: BLE001
            continue
        if '\ufffd' not in t[:30000]:
            break
    t = re.sub(r'(?is)<(script|style|noscript)\b.*?</\1>', ' ', t)
    t = re.sub(r'(?s)<[^>]+>', ' ', t)
    t = html.unescape(t)
    return re.sub(r'\s+', '', t)


def norm(x):
    return re.sub(r'\s+', '', unicodedata.normalize('NFKC', x))


def rows_of(path):
    for line in open(path, encoding='utf-8'):
        if line.startswith('#') or not line.strip():
            continue
        f = [x.strip() for x in line.rstrip('\n').split(' | ')]
        if len(f) >= 5:
            yield f


def main(names):
    res = {}
    for path in sorted(glob.glob(os.path.join(RES, 'verify', 'N*.md'))):
        pre = os.path.basename(path).split('_')[0]
        if names and pre not in names:
            continue
        res[pre] = {}
        for f in rows_of(path):
            rid, status, quote, url = f[0], f[1], f[2], f[3]
            if status.startswith(('NOT FOUND', 'GOOGLE', 'SEARCH', 'COMPUTED')):      # rows that were read by other means (a browser session, the index of a search engine)
                res[pre][rid] = [url, None, 'the report says: ' + status.lower()]
                continue
            data, err = fetch(url)
            if data is None:
                res[pre][rid] = [url, False, 'could not fetch the page: ' + err]
                continue
            text = to_text(data)
            ok = re.sub(r'\s+', '', quote) in text or norm(quote) in norm(text)
            res[pre][rid] = [url, ok, '' if ok else 'the quote was not found on the page']
        print(pre, 'rows', len(res[pre]), '| found', sum(1 for v in res[pre].values() if v[1] is True),
              '| missing', sum(1 for v in res[pre].values() if v[1] is False))
    allr = {}
    if os.path.exists(OUT):
        allr = json.load(open(OUT, encoding='utf-8'))
    allr.update(res)
    json.dump(allr, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    for pre, d in sorted(allr.items()):
        for rid, v in d.items():
            if v[1] is not True:
                print('  MISSING %s:%s  %s  %s' % (pre, rid, v[2], v[0][:100]))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
