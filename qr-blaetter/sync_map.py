"""Überträgt die Stationsdaten aus data.py in ../index.html (Bereich zwischen /*DATA*/ und /*END*/)."""
import os, re
from data import js
HERE = os.path.dirname(os.path.abspath(__file__))
p = os.path.join(HERE, '..', 'index.html')
s = open(p, encoding='utf-8').read()
s2 = re.sub(r'/\*DATA\*/.*?/\*END\*/', lambda m: js(), s, flags=re.S)
open(p, 'w', encoding='utf-8').write(s2)
print('index.html aktualisiert' if s2 != s else 'index.html war schon aktuell')
