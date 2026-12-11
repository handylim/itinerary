import re, html, sys, json, os
def tables(fn):
    s = open(fn, encoding='utf-8', errors='replace').read()
    body = re.sub(r'<script.*?</script>|<style.*?</style>', ' ', s, flags=re.S)
    out = []
    for tb in re.findall(r'<table.*?</table>', body, flags=re.S):
        rows = []
        for r in re.findall(r'<tr[^>]*>(.*?)</tr>', tb, flags=re.S):
            cells = []
            for attrs, txt in re.findall(r'<t[dh]([^>]*)>(.*?)</t[dh]>', r, flags=re.S):
                m = re.search(r'colspan="?(\d+)', attrs); span = int(m.group(1)) if m else 1
                raw = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', txt))).strip()
                cells += [raw] * span
            if cells: rows.append(cells)
        out.append(rows)
    return out
def load(route, tab='down1'):
    """weekday (…1) timetable of one direction -> dict(title, dir, nums, notes, stops[name] = (fares, times), order)"""
    T = tables('%s_%s.html' % (route, tab))
    if len(T) < 2: return None
    rows = T[1]
    first = next(i for i, c in enumerate(rows[1]) if c == '停留所') + 1
    nums = rows[0][first:]
    notes = rows[1][first:]
    stops, order = {}, []
    for r in rows[2:]:
        name = r[first - 1]
        if not name or name == '停留所': continue
        stops[name] = (r[:first], r[first:])
        order.append(name)
    return dict(route=route, tab=tab, title=T[0][0], dirrow=T[0][1] if len(T[0]) > 1 else [], nums=nums, notes=notes, stops=stops, order=order, first=first)
def show(route, tab, keys=None, maxn=99, full=False):
    d = load(route, tab)
    print('== %s_%s | %s | %s' % (route, tab, ' / '.join(d['title']), ' / '.join(d['dirrow'])))
    print('   nos  :', ' '.join(x or '-' for x in d['nums'][:maxn]))
    print('   notes:', ' '.join(x or '-' for x in d['notes'][:maxn]))
    for name in d['order']:
        if keys and not any(k in name for k in keys): continue
        fares, times = d['stops'][name]
        print('   %-20s %-9s| %s' % (name[:20], '/'.join(fares), ' '.join(times[:maxn])))
    return d
def dest(d):
    """last stop served by each departure"""
    res = []
    for c in range(len(d['nums'])):
        last = None
        for name in d['order']:
            t = d['stops'][name][1][c]
            if re.match(r'^\d', t): last = name
        res.append((d['nums'][c], last))
    return res
if __name__ == '__main__':
    route, tab = sys.argv[1], sys.argv[2]
    keys = sys.argv[3:]
    d = show(route, tab, keys)
    print('   ends :', ' '.join('%s>%s' % x for x in dest(d)))
