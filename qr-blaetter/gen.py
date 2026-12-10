"""Erzeugt die A4-QR-Blätter (eine Seite pro Station) als HTML.
Aufruf:  python3 gen.py [dark|light] [BASIS-URL]
Danach:  python3 pdf.py   (macht aus den HTML-Dateien die PDFs)
Stationsdaten kommen aus data.py – dort Stationen ändern, nicht hier."""
import heapq, math, sys, html, os, segno
import numpy as np, cv2
from data import AREA, DEP, S, NS, BLK, RM, N, ROAD, SPUR, URL as DEFAULT_URL

LIGHT = len(sys.argv) > 1 and sys.argv[1] == "light"
URL = sys.argv[2] if len(sys.argv) > 2 else DEFAULT_URL
HERE = os.path.dirname(os.path.abspath(__file__))
FONT = os.path.join(HERE, "node_modules/@fontsource")

ADJ = {}
for a, b in ROAD + SPUR:
    w = math.dist(N[a], N[b]); ADJ.setdefault(a, []).append((b, w)); ADJ.setdefault(b, []).append((a, w))

def path(a, b):
    d = {a: 0}; pr = {}; q = [(0, a)]
    while q:
        du, u = heapq.heappop(q)
        if u == b: break
        if du > d.get(u, 1e9): continue
        for v, w in ADJ[u]:
            if du + w < d.get(v, 1e9): d[v] = du + w; pr[v] = u; heapq.heappush(q, (du + w, v))
    r = [b]
    while r[0] != a: r.insert(0, pr[r[0]])
    return [N[k] for k in r]

if LIGHT:
    C = dict(bg='#ffffff', ink='#0b1622', mut='#55697d', pan='#f1f5f9', line='#d5dee8', blk='#dfe7ef', blkS='#c9d4df', rm='#eef3f8', rmS='#c3cfdb', road='#b8c7d6', grass='#dff0e6', map='#f7fafc')
else:
    C = dict(bg='#07111c', ink='#eef4fb', mut='#8fa6bd', pan='#0d1c2b', line='#21384f', blk='#16283a', blkS='#28435d', rm='#192d40', rmS='#22394f', road='#2a4763', grass='#10291f', map='#0a1826')

def blip(area, r=16):
    _, _, col, ink, d = AREA[area]
    return (f'<circle r="{r}" fill="{col}" stroke="#fff" stroke-width="{r*.16}"/>'
            f'<g transform="translate({-r*.6} {-r*.6}) scale({r*.05})"><path d="{d}" fill="{ink}" fill-rule="evenodd"/></g>')

def minimap(here, nxt):
    o = ['<svg viewBox="45 135 1540 745" class="mm">']
    for x, y, w, h in BLK: o.append(f'<rect x="{x+6}" y="{y+8}" width="{w}" height="{h}" fill="#000" opacity="{.08 if LIGHT else .5}"/>')
    for x, y, w, h in BLK: o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{C["blk"]}" stroke="{C["blkS"]}" stroke-width="1.5"/>')
    o.append(f'<rect x="810" y="272" width="130" height="380" rx="6" fill="{C["grass"]}"/>')
    for r in RM:
        st = r[4] if len(r) > 4 else None; col = AREA[S[st-1][3]][2] if st else C['rmS']
        o.append(f'<rect x="{r[0]+3}" y="{r[1]+3}" width="{r[2]-6}" height="{r[3]-6}" rx="3" fill="{C["rm"]}" stroke="{col}" stroke-opacity="{.6 if st else 1}" stroke-width="1.5"/>')
    for a, b in ROAD: o.append(f'<line x1="{N[a][0]}" y1="{N[a][1]}" x2="{N[b][0]}" y2="{N[b][1]}" stroke="{C["road"]}" stroke-width="13" stroke-linecap="round"/>')
    for a, b in SPUR: o.append(f'<line x1="{N[a][0]}" y1="{N[a][1]}" x2="{N[b][0]}" y2="{N[b][1]}" stroke="{C["road"]}" stroke-width="7" stroke-linecap="round"/>')
    d = 'M' + 'L'.join(f'{x} {y}' for x, y in path(f's{here}', f's{nxt}'))
    o.append(f'<path d="{d}" fill="none" stroke="#ff3d8b" stroke-width="28" stroke-linecap="round" stroke-linejoin="round" opacity=".25"/><path d="{d}" fill="none" stroke="#ff3d8b" stroke-width="11" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="18 12"/>')
    o.append('<text x="875" y="465" text-anchor="middle" fill="#3f7a60" font-family="BC" font-weight="700" font-size="20" letter-spacing="4" transform="rotate(-90 875 465)">PAUSENHOF</text>')
    for s in S:
        if s[0] in (here, nxt): continue
        o.append(f'<g transform="translate({s[4][0]} {s[4][1]})" opacity=".6">{blip(s[3], 20)}</g>')
    t = S[nxt-1]; o.append(f'<g transform="translate({t[4][0]} {t[4][1]})"><circle r="44" fill="none" stroke="#ff3d8b" stroke-width="5"/>{blip(t[3], 32)}</g>')
    h = S[here-1]; x, y = h[4]
    o.append(f'<g transform="translate({x} {y})"><circle r="56" fill="#2ee6c8" opacity=".22"/>{blip(h[3], 34)}<g transform="translate(-74 0)"><path d="M-18 -17 24 0-18 17-8 0z" fill="#fff" stroke="#2ee6c8" stroke-width="4" stroke-linejoin="round"/></g></g>')
    ly = y + 84 if y < 700 else y - 66
    o.append(f'<text x="{x}" y="{ly}" text-anchor="middle" fill="#2ee6c8" stroke="{C["map"]}" stroke-width="8" paint-order="stroke" font-family="BC" font-weight="800" font-size="40">DU BIST HIER</text>')
    o.append('</svg>')
    return ''.join(o)

PIN_D = 'M12 1.8a7.6 7.6 0 0 0-7.6 7.6c0 5.6 7.6 12.8 7.6 12.8s7.6-7.2 7.6-12.8A7.6 7.6 0 0 0 12 1.8zm0 10.4a2.9 2.9 0 1 1 0-5.8 2.9 2.9 0 0 1 0 5.8z'

def qrsvg(n):
    """QR mit Logo in der Mitte; wählt eine Maske, bei der der Code trotz Logo lesbar bleibt."""
    det = cv2.QRCodeDetector(); want = f'{URL}#station-{n}'
    for mk in [None] + list(range(8)):
        q = segno.make(want, error='h', boost_error=False, mask=mk)
        m = q.matrix; size = len(m); qz = 2; tot = size + 2*qz
        a = np.full((tot, tot), 255, np.uint8)
        for y, row in enumerate(m):
            for x, v in enumerate(row):
                if v: a[y+qz, x+qz] = 0
        c = tot/2; lw = tot*0.17
        a[int(c-lw/2):int(c+lw/2)+1, int(c-lw/2):int(c+lw/2)+1] = 128
        img = cv2.resize(a, (tot*12, tot*12), interpolation=cv2.INTER_NEAREST)
        if det.detectAndDecode(cv2.copyMakeBorder(img, 40, 40, 40, 40, cv2.BORDER_CONSTANT, value=255))[0] == want: break
    else:
        raise SystemExit(f'Keine QR-Maske funktioniert für Station {n}')
    d = ''.join(f'M{x+qz} {y+qz}h1v1h-1z' for y, row in enumerate(m) for x, v in enumerate(row) if v)
    logo = (f'<rect x="{c-lw/2}" y="{c-lw/2}" width="{lw}" height="{lw}" rx="{lw*.22}" fill="#fff"/>'
            f'<rect x="{c-lw/2+.6}" y="{c-lw/2+.6}" width="{lw-1.2}" height="{lw-1.2}" rx="{lw*.18}" fill="#ff3d8b"/>'
            f'<g transform="translate({c-lw*.32} {c-lw*.34}) scale({lw*.64/24})"><path d="{PIN_D}" fill="#fff"/></g>')
    return f'<svg viewBox="0 0 {tot} {tot}" shape-rendering="crispEdges" class="qr"><rect width="{tot}" height="{tot}" fill="#fff"/><path d="{d}" fill="#07111c"/><g shape-rendering="geometricPrecision">{logo}</g></svg>'

PIN = f'<svg viewBox="0 0 24 24" width="22" height="22"><path d="{PIN_D}" fill="#fff"/></svg>'
HEART = '<svg class="hb" viewBox="0 0 1000 40" preserveAspectRatio="none"><path d="M0 22H560l14-16 12 32 12-22 8 6H1000" fill="none" stroke="#ff6a2b" stroke-width="3" stroke-linejoin="round"/></svg>'
E = html.escape

def room_txt(r): return f'Raum {r}' if r.startswith('E') else r

def page(s):
    n, name, room, area, p, deps, desc, q = s
    nx = n % NS + 1; t = S[nx-1]; an, aname, col, ink, _ = AREA[area]
    tags = ''.join('<span class="tag" style="background:#fff;color:#07111c;border:1px solid #c3cfdb">Alle Fachrichtungen</span>' if d == 'ALLE'
                   else f'<span class="tag" style="background:{DEP[d][1]}">{d} <em>{E(DEP[d][0])}</em></span>' for d in deps)
    big = 'long' if len(name) > 18 or max(len(w) for w in name.split()) > 13 else ''
    if q:
        rz = f'<div class="bh">Rätsel-Station · Bereich {an}</div><div class="bq">{E(q)}</div><div class="bf">Kreuz die richtige Antwort auf deiner Rallye-Karte an und trag den orangen Buchstaben ins Kästchen „Station {n}“ ein.</div>'
    else:
        r = next(x for x in S if x[3] == area and x[7])
        rz = f'<div class="bh">Rätsel-Rallye · Bereich {an}</div><div class="bq sm">Hier gibt’s keine Rätselfrage.</div><div class="bf">Die Frage für den Bereich „{E(aname)}“ findest du bei Station {r[0]}: {E(r[1])}.</div>'
    nm = 'Zurück zum Empfang – Stempel & Goodie abholen!' if n == NS else room_txt(t[2])
    hdr_ink = '#fff' if ink == '#ffffff' else ink
    return f'''<section class="pg">
<header><span>Tag der offenen Tür · HTL Wolfsberg</span><span>Fr 11.12.2026 · 13:00–17:00 Uhr</span></header>
{HEART}
<div class="hero">
  <svg class="bl" viewBox="-30 -30 60 60">{blip(area, 24)}</svg>
  <div><div class="kick"><span class="ab" style="background:{col};color:{hdr_ink}">Bereich {an} · {E(aname)}</span> Station {n} / {NS}</div>
  <h1 class="{big}">{E(name)}</h1>
  <div class="room">{E(room_txt(room))}</div></div>
</div>
<p class="desc">{E(desc)}</p>
<div class="tags">{tags}</div>
<div class="mid">
  <div class="qrc">
    <div class="qh">{PIN}<span>Digitaler Wegweiser</span></div>
    {qrsvg(n)}
    <div class="qt"><b>Scan mich!</b> Die Karte zeigt dir am Handy, wo du gerade bist, und den Weg zur nächsten Station.</div>
    <div class="qs">Kamera öffnen · QR-Code scannen · kein App-Download nötig</div>
  </div>
  <div class="side">
    <div class="box rz {'on' if q else ''}">{rz}</div>
    <div class="box nx"><div class="bh">Nächste Station ▸</div>
      <div class="nr"><svg viewBox="-30 -30 60 60" width="46" height="46">{blip(t[3], 24)}</svg><div><div class="nn">{nx} · {E(t[1])}</div><div class="nm">{E(nm)}</div></div></div>
    </div>
  </div>
</div>
<div class="map">{minimap(n, nx)}<div class="mleg"><span><i style="background:#2ee6c8"></i>Du bist hier</span><span><i style="background:#ff3d8b"></i>Weg zur nächsten Station</span><span class="r">Erdgeschoss · 1. Stock: Physik &amp; Chemie, Informatikräume 1 &amp; 2</span></div></div>
<footer><span>htl-wolfsberg.at</span><span>Station {n}</span></footer>
</section>'''

def ff(fam, w, f): return f'@font-face{{font-family:{fam};font-weight:{w};src:url(file://{FONT}/{f})}}'
css = '\n'.join([ff('BC', w, f'barlow-condensed/files/barlow-condensed-latin-{w}-normal.woff2') for w in (600, 700, 800)] +
                [ff('B', w, f'barlow/files/barlow-latin-{w}-normal.woff2') for w in (400, 600)]) + f'''
@page{{size:A4;margin:0}}
*{{box-sizing:border-box}}
body{{margin:0;font-family:B,sans-serif;color:{C['ink']};-webkit-print-color-adjust:exact;print-color-adjust:exact}}
.pg{{width:210mm;height:297mm;padding:11mm 13mm 9mm;background:{C['bg']};display:flex;flex-direction:column;page-break-after:always;overflow:hidden}}
header,footer{{display:flex;justify-content:space-between;font:700 11pt BC;letter-spacing:.04em;text-transform:uppercase;color:{C['mut']}}}
header span:first-child{{color:{C['ink']}}}
.hb{{width:100%;height:9mm;margin:1mm 0 3mm}}
.hero{{display:flex;gap:6mm;align-items:center}}
.bl{{width:30mm;height:30mm;flex:none}}
.kick{{font:700 13pt BC;color:{C['mut']};text-transform:uppercase;letter-spacing:.03em;display:flex;gap:3mm;align-items:center}}
.ab{{padding:.6mm 2.5mm;border-radius:1.5mm}}
h1{{margin:1mm 0 0;font:800 54pt/0.95 BC;text-transform:uppercase}}
h1.long{{font-size:38pt}}
.room{{font:700 18pt BC;color:{C['mut']};margin-top:1mm}}
.desc{{font-size:14pt;margin:4mm 0 3mm;line-height:1.35}}
.tags{{display:flex;flex-wrap:wrap;gap:2mm}}
.tag{{font:700 11pt BC;padding:1mm 3mm;border-radius:2mm;color:#07111c}}
.tag em{{font-style:normal;font-weight:600;opacity:.8}}
.mid{{display:grid;grid-template-columns:90mm 1fr;gap:6mm;margin-top:6mm;align-items:start}}
.qrc{{background:#fff;border-radius:5mm;overflow:hidden;color:#07111c;border:{'1.5px solid #d5dee8' if LIGHT else '0'}}}
.qh{{background:#ff3d8b;color:#fff;display:flex;align-items:center;justify-content:center;gap:2mm;padding:2.6mm;font:800 19pt BC;text-transform:uppercase;letter-spacing:.04em}}
.qr{{display:block;width:64mm;height:64mm;margin:2.5mm auto 1mm}}
.qt{{padding:0 6mm;font-size:11.5pt;line-height:1.3;text-align:center}}
.qt b{{display:block;font:800 17pt BC;text-transform:uppercase;color:#ff3d8b}}
.qs{{margin:2.5mm 5mm 4mm;padding-top:2mm;border-top:1px solid #e2e8f0;font:600 10pt BC;color:#55697d;text-align:center;text-transform:uppercase;letter-spacing:.03em}}
.side{{display:flex;flex-direction:column;gap:5mm}}
.box{{border-radius:4mm;padding:4mm 4.5mm;background:{C['pan']};border:1px solid {C['line']}}}
.rz.on{{border:1.5px dashed #ffc93c;background:{'#fff8e1' if LIGHT else 'rgba(255,201,60,.07)'}}}
.bh{{font:700 12pt BC;text-transform:uppercase;letter-spacing:.03em;color:{'#b8860b' if LIGHT else '#ffc93c'}}}
.nx .bh{{color:#ff3d8b}}
.bq{{font:700 19pt/1.1 BC;margin:2mm 0 3mm}}
.bq.sm{{font-size:15pt}}
.bf{{font-size:10.5pt;color:{C['mut']};line-height:1.35}}
.nr{{display:flex;gap:3mm;align-items:center;margin-top:2mm}}
.nn{{font:800 15pt/1.05 BC;text-transform:uppercase}}
.nm{{font:600 12pt BC;color:{C['mut']}}}
.map{{margin-top:5mm;flex:1;min-height:0;display:flex;flex-direction:column;background:{C['map']};border:1px solid {C['line']};border-radius:4mm;padding:2mm 2mm 2.5mm}}
.mm{{display:block;width:100%;flex:1;min-height:0}}
.mleg{{display:flex;gap:5mm;font:600 10pt BC;color:{C['mut']};padding:0 2mm;text-transform:uppercase}}
.mleg i{{display:inline-block;width:3mm;height:3mm;border-radius:50%;margin-right:1.5mm;vertical-align:-1px}}
.mleg .r{{margin-left:auto}}
footer{{margin-top:3mm;font-size:9.5pt}}
'''
out = f'<!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><style>{css}</style></head><body>' + ''.join(page(s) for s in S) + '</body></html>'
fn = os.path.join(HERE, f'sheets_{"light" if LIGHT else "dark"}.html')
open(fn, 'w').write(out)
print('geschrieben:', fn, '·', URL)
