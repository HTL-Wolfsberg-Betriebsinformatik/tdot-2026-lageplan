# Tag der offenen Tür 2026 – Lageplan im Spielkarten-Stil

Interaktiver Lageplan des Erdgeschoßes der HTL Wolfsberg für den Tag der offenen Tür (Fr 11.12.2026).
Besucher klicken auf die Stations-Marker, setzen Wegpunkte und haken besuchte Stationen ab.
An jeder Station hängt ein A4-Blatt mit QR-Code („Digitaler Wegweiser“). Beim Scannen öffnet sich die Karte
an dieser Station, die Station wird abgehakt und die Route zur nächsten Station wird angezeigt.

**Live:** https://htl-wolfsberg-betriebsinformatik.github.io/tdot-2026-lageplan/
**Direkt an einer Station:** `…/tdot-2026-lageplan/#station-5`

## Aufbau

| Datei | Inhalt |
|---|---|
| `index.html` | Die komplette Karte (HTML, CSS, JavaScript in einer Datei, keine Abhängigkeiten) |
| `qr-blaetter/data.py` | **Alle Stationsdaten**: Namen, Räume, Bereiche, Fachrichtungen, Rätselfragen, Grundriss-Koordinaten, Gänge |
| `qr-blaetter/gen.py` | Erzeugt die A4-Blätter als HTML (dunkel oder druckerfreundlich) |
| `qr-blaetter/pdf.py` | Macht daraus die PDFs in `qr-blaetter/pdf/` |
| `qr-blaetter/sync_map.py` | Überträgt geänderte Stationsdaten aus `data.py` in `index.html` |

## Stationen ändern

1. In `qr-blaetter/data.py` die Liste `S` anpassen. Je Station:
   `(Nr, Name, Raum, Bereich, (x, y), [Fachrichtungen], Beschreibung, Rätselfrage oder None)`.
   Die Koordinaten beziehen sich auf den Grundriss aus dem A3-Lageplan (ca. 1650 × 1170 Pixel).
2. Neue Station? Zusätzlich in `RM` (Raum-Rechteck), `N` (Gang-Knoten) und `ROAD`/`SPUR` (Verbindungen) eintragen,
   sonst findet die Routenberechnung den Weg nicht.
3. Karte aktualisieren und Blätter neu erzeugen:

```bash
cd qr-blaetter
pip install -r requirements.txt && playwright install chromium
npm install
python3 sync_map.py
python3 gen.py dark && python3 gen.py light && python3 pdf.py
```

## Technik (für den Unterricht interessant)

- **Pan & Zoom** ohne Bibliothek: eine SVG-Gruppe mit `translate/scale`, Marker bleiben gleich groß (wie Blips in Spielkarten).
- **Routen**: Die Gänge sind ein Graph, der Weg wird mit dem **Dijkstra-Algorithmus** berechnet.
- **QR-Einstieg** über den URL-Hash (`#station-N`, Event `hashchange`).
- **Fortschritt** wird nur im Browser des Besuchers gespeichert (`localStorage`), es gibt keinen Server.
- Die QR-Codes verwenden Fehlerkorrektur-Stufe H, damit das Logo in der Mitte nicht stört.
