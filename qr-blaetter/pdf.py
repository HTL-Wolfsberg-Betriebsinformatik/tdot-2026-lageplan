"""Macht aus sheets_light.html das druckfertige A4-PDF (die dunkle Variante wird nicht mehr verwendet) (braucht: pip install playwright && playwright install chromium)."""
import os
from playwright.sync_api import sync_playwright
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'pdf'); os.makedirs(OUT, exist_ok=True)
with sync_playwright() as p:
    b = p.chromium.launch()
    for v, name in [('light', 'TdoT QR-Wegweiser A4 druckerfreundlich.pdf')]:
        src = os.path.join(HERE, f'sheets_{v}.html')
        if not os.path.exists(src): continue
        pg = b.new_page(); pg.goto('file://' + src); pg.wait_for_timeout(500)
        pg.pdf(path=os.path.join(OUT, name), format='A4', print_background=True, prefer_css_page_size=True)
        print('PDF:', name)
    b.close()
