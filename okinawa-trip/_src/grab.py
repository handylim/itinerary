#!/usr/bin/env python3
"""Prints what a page says about something, without reading the whole page: for research by hand.

    python3 grab.py URL REGEX [REGEX ...]        (case-insensitive; each regex gets up to 3 hits with context)
    python3 grab.py URL --list REGEX             (only the URLs that a page links to whose address or text matches REGEX)

The page is fetched once (cached under research/tools/qcache, the same cache quotecheck.py uses) and reduced to its text with single
spaces, so a sentence can be copied exactly from the output into a report row."""
import hashlib
import html
import os
import re
import sys
import time
import urllib.parse
import urllib.request

SRC = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(SRC, 'research', 'tools', 'qcache')
UA = 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Safari/605.1.15'


def fetch(url):
    os.makedirs(CACHE, exist_ok=True)
    fn = os.path.join(CACHE, hashlib.sha1(url.encode()).hexdigest() + '.html')
    if os.path.exists(fn) and os.path.getsize(fn) > 200:
        return open(fn, 'rb').read()
    req = urllib.request.Request(url, headers={'User-Agent': UA, 'Accept-Language': 'ja,en;q=0.8'})
    with urllib.request.urlopen(req, timeout=40) as r:
        data = r.read()
    open(fn, 'wb').write(data)
    time.sleep(1.0)
    return data


def decode(data):
    m = re.search(rb'charset=["\']?([A-Za-z0-9_\-]+)', data[:6000])
    for e in ([m.group(1).decode('ascii', 'ignore')] if m else []) + ['utf-8', 'shift_jis', 'euc-jp', 'cp932']:
        try:
            t = data.decode(e)
        except Exception:  # noqa: BLE001
            continue
        if '\ufffd' not in t[:30000]:
            return t
    return data.decode('utf-8', 'replace')


def text_of(t):
    t = re.sub(r'(?is)<(script|style|noscript)\b.*?</\1>', ' ', t)
    t = re.sub(r'(?s)<[^>]+>', ' ', t)
    t = html.unescape(t)
    return re.sub(r'\s+', ' ', t)


def main(argv):
    url = argv[0]
    try:
        raw = decode(fetch(url))
    except Exception as e:  # noqa: BLE001
        print('FETCH FAILED', url, str(e)[:120])
        return 1
    if argv[1] == '--list':
        pat = re.compile(argv[2], re.I)
        seen = []
        for href, inner in re.findall(r'(?is)<a[^>]+href=["\']([^"\']+)["\'][^>]*>(.*?)</a>', raw):
            label = re.sub(r'\s+', ' ', text_of(inner)).strip()[:60]
            full = urllib.parse.urljoin(url, href)
            if (pat.search(full) or pat.search(label)) and (full, label) not in seen:
                seen.append((full, label))
        for full, label in seen[:40]:
            print(label[:50], '|', full[:150])
        return 0
    txt = text_of(raw)
    print('PAGE', len(txt), 'chars of text |', re.search(r'(?is)<title>(.*?)</title>', raw).group(1).strip()[:80] if re.search(r'(?is)<title>(.*?)</title>', raw) else '')
    for pat in argv[1:]:
        n = 0
        for m in re.finditer(pat, txt, re.I):
            a, b = max(0, m.start() - 130), min(len(txt), m.end() + 150)
            print(' [%s] …%s…' % (pat[:18], txt[a:b]))
            n += 1
            if n >= 3:
                break
        if not n:
            print(' [%s] no hit' % pat[:18])
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
