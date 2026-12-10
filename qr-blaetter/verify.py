"""Prüft, ob jeder QR-Code in den PDFs lesbar ist und auf die richtige Station zeigt."""
import glob, os, sys
import numpy as np, pypdfium2 as pdfium, zxingcpp
from data import URL, NS

HERE = os.path.dirname(os.path.abspath(__file__))
ok = True
for f in sorted(glob.glob(os.path.join(HERE, 'pdf', '*.pdf'))):
    doc = pdfium.PdfDocument(f); bad = []
    for i in range(len(doc)):
        img = np.ascontiguousarray(np.squeeze(doc[i].render(scale=90 / 72, grayscale=True).to_numpy()))  # ohne PIL
        if not any(r.text == f'{URL}#station-{i+1}' for r in zxingcpp.read_barcodes(img)): bad.append(i + 1)
    name = os.path.basename(f)
    if len(doc) != NS: bad.append(f'{len(doc)} Seiten statt {NS}')
    print(f'{"OK  " if not bad else "FEHLER"} {name}: {len(doc)} Seiten' + (f', Probleme bei {bad}' if bad else ''))
    ok &= not bad
sys.exit(0 if ok else 1)
