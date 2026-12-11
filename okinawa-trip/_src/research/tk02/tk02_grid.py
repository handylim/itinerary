#!/usr/bin/env python3
"""TK01/TK02 weekday timetable as a grid, from the official PDF (Tokyo Bus, 新ダイヤ R8年8月).
The PDF's text layer drops empty cells, so columns cannot be aligned from it; instead the page is rendered,
cut into two overlapping pieces and OCR'd with bounding boxes (macOS Vision).  Buses are numbered on the
page (本数); every time is placed by its x centre under its bus number and by its y centre in its stop row.
Run:  python3 tk02_grid.py            -> tk02_wd.json  {'up': {stop: {bus: 'h:mm'}}, 'down': {...}}
      python3 tk02_grid.py print      -> the grid"""
import json, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); RES = os.path.dirname(HERE); OCR = os.path.join(RES, 'ocr')
PDF = os.path.join(HERE, 'tk0102-2026.pdf'); OUT = os.path.join(HERE, 'tk02_wd.json')
W = 10800                       # render width of the landscape page (two tables side by side, TK02 on the right)
PIECES = [  # name, x, y, w, h (page px), scale %  -> the tool writes 2x that
 ('right', 5600, 820, 5200, 3000, 55),
 ('left', 3300, 750, 3300, 3700, 100)]
UP = ['琉球ホテル＆リゾート', '糸満市役所', 'サザンビーチホテル＆リゾート沖縄', '道の駅いとまん', 'アウトレットモールあしびなー', 'イーアス沖縄豊崎', '瀬長島ホテル ウミカジテラス',
      'ストーリーライン瀬長島', '赤嶺駅', '那覇空港', '波の上ビーチ（那覇クルーズターミナル）', '那覇商業高校（松山入口）', '国際通り入口']
DOWN = ['国際通り入口', '那覇商業高校（松山入口）', '波の上ビーチ（那覇クルーズターミナル）', '那覇空港', '赤嶺駅', '瀬長島ホテル ウミカジテラス', 'ストーリーライン瀬長島',
        'アウトレットモールあしびなー', 'イーアス沖縄豊崎', 'サザンビーチホテル＆リゾート沖縄', '糸満市役所', '道の駅いとまん', '琉球ホテル＆リゾート']


def tokens():
    if not os.path.exists(os.path.join(HERE, 'p0_hi.png')):
        subprocess.run([os.path.join(OCR, 'pdf2png'), PDF, '0', str(W), os.path.join(HERE, 'p0_hi.png')], check=True, capture_output=True)
    out = []
    for name, x, y, w, h, sc in PIECES:
        png = os.path.join(HERE, 'p0_%s.png' % name); txt = os.path.join(HERE, 'p0_%s.ocr.txt' % name)
        if not os.path.exists(txt):
            subprocess.run([os.path.join(OCR, 'crop'), os.path.join(HERE, 'p0_hi.png'), str(x), str(y), str(w), str(h), str(sc), png], check=True, capture_output=True)
            with open(txt, 'w') as f:
                subprocess.run([os.path.join(OCR, 'ocr'), png], check=True, stdout=f)
        s = sc / 50.0                           # crop tool writes 2x
        for line in open(txt, encoding='utf-8'):
            p = line.split(' ', 4)
            if len(p) != 5:
                continue
            yy, xx, ww, hh, t = int(p[0]), int(p[1]), int(p[2]), int(p[3]), p[4].strip()
            X = x + (xx + ww / 2) / s
            if (name == 'left' and X > x + w - 120) or (name == 'right' and X < x + 120):
                continue                      # a column cut by the edge of the piece (the other piece has it whole)
            out.append((y + (yy + hh / 2) / s, X, hh / s, t))
    return out


def build():
    T = tokens()
    grid = {'up': {}, 'down': {}}
    for block, stops, (y0, y1) in (('up', UP, (1000, 2560)), ('down', DOWN, (2760, 4150))):
        # bus numbers of this block: short integer tokens in the header band just above its rows
        hdr_y = 1000 if block == 'up' else 2673
        nums = [(X, int(t)) for Y, X, H, t in T if abs(Y - hdr_y) < 75 and t.isdigit() and len(t) <= 2 and X > (3600 if block == 'up' else 3350)]   # up: the first, unnumbered column is the 7:40 TK01 bus
        rows = []
        for Y, X, H, t in T:
            if y0 <= Y <= y1 and ':' in t and len(t) <= 5 and t.replace(':', '').isdigit() and not (block == 'up' and X < 3560):
                c = [r for r in rows if abs(r['y'] - Y) < 45]
                if c: c[0]['items'].append((X, t))
                else: rows.append({'y': Y, 'items': [(X, t)]})
        rows.sort(key=lambda r: r['y'])
        if len(rows) != len(stops):
            print('!! %s: %d rows found, %d stops expected' % (block, len(rows), len(stops)), file=sys.stderr)
        for r, stop in zip(rows, stops):
            g = grid[block][stop] = {}
            for X, t in r['items']:
                bus = min(nums, key=lambda n: abs(n[0] - X))[1] if nums else None
                g[str(bus)] = t
    json.dump(grid, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    return grid


if __name__ == '__main__':
    g = build()
    if len(sys.argv) > 1 and sys.argv[1] == 'print':
        for block in ('up', 'down'):
            print('==', block)
            for stop, row in g[block].items():
                print('  %-26s %s' % (stop[:26], ' '.join('%s:%s' % (b, t) for b, t in sorted(row.items(), key=lambda kv: int(kv[0])))))
    print('saved', OUT)
