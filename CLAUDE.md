# CLAUDE.md – TdoT 2026 Lageplan (HTL Wolfsberg)

## Worum es geht
Interaktiver Lageplan des Erdgeschoßes der HTL Wolfsberg für den **Tag der offenen Tür, Fr 11.12.2026, 13–17 Uhr**,
im Stil der Spielkarte von GTA 6: dunkle Nachtkarte, extrudierte Gebäude, Gänge als Straßen, runde „Blips“ als Marker.
Grundlage ist der A3-Prospekt „20261209_TdoT_Prospekt_A3_Druck_V2“ (Seite 2 = Lageplan).

- Live (GitHub Pages, Branch `main`, Root): https://htl-wolfsberg-betriebsinformatik.github.io/tdot-2026-lageplan/
- Repo: https://github.com/HTL-Wolfsberg-Betriebsinformatik/tdot-2026-lageplan
- An jeder Station hängt ein A4-Blatt mit QR-Code „Digitaler Wegweiser“ → `…/#station-N`

Sprache: Oberfläche, Texte, Commit-Messages und Kommentare auf **Deutsch** (österreichisch: „Erdgeschoß“ ist ok).
Zielgruppe: Schüler:innen der 8./9. Schulstufe und Eltern, überwiegend am Handy.

## Dateien
| Pfad | Rolle |
|---|---|
| `index.html` | Die komplette Web-App: HTML, CSS, JS in **einer Datei**, kein Build, keine Bibliotheken |
| `qr-blaetter/data.py` | **Single Source of Truth** für alle Stationsdaten, Bereiche, Grundriss und Gang-Graph |
| `qr-blaetter/sync_map.py` | Schreibt die Daten aus `data.py` in `index.html` (Block zwischen `/*DATA*/` und `/*END*/`) |
| `qr-blaetter/gen.py` | Erzeugt die A4-Blätter als HTML: `python3 gen.py light` (optional 2. Argument = Basis-URL); die dunkle Variante wird nicht mehr verwendet |
| `qr-blaetter/pdf.py` | Rendert `sheets_*.html` mit Playwright zu `qr-blaetter/pdf/*.pdf` |
| `qr-blaetter/build.py` | Ein Befehl für alles (sync → gen → pdf → verify) |
| `qr-blaetter/verify.py` | Prüft alle QR-Codes in den PDFs |
| `qr-blaetter/fonts/` | Barlow / Barlow Condensed als woff2 (OFL) |
| `qr-blaetter/Dockerfile`, `docker-compose.yml`, `.devcontainer/` | Umgebung ohne lokale Installation |
| `qr-blaetter/pdf/` | Druckfertiges PDF (nur druckerfreundlich), 18 Seiten A4 |

## Wichtigste Regel: Datenfluss
`data.py` → `sync_map.py` → `index.html` und `data.py` → `gen.py` → `pdf.py`.
- **Den `/*DATA*/…/*END*/`-Block in `index.html` nie von Hand ändern**, sonst überschreibt ihn der nächste Sync.
- Nach jeder Datenänderung beides ausführen: `python3 sync_map.py` und (falls Blätter betroffen) `gen.py` + `pdf.py`.

## Datenmodell (`data.py`)
- `S`: Liste der Stationen, Tupel `(Nr, Name, Raum, Bereich, (x, y), [Fachrichtungen], Beschreibung, Rätselfrage|None)`.
  - `Fachrichtungen`: `AT`, `BI`, `ME`, `WIM` oder `['ALLE']`.
  - Rätselfrage nur bei den 9 Rätsel-Stationen (eine pro Bereich): 1, 2, 5, 6, 7, 10, 11, 16, 17. **Antworten stehen absichtlich nirgends.**
- `AREA`: 9 Bereiche `a1`–`a9` = `(Nummer, Name, Farbe, Icon-Farbe, SVG-Pfad 24×24, fill-rule evenodd)`. Farben entsprechen dem Prospekt.
- `DEP`: die 4 Fachrichtungen mit Farben (AT `#ff5a5a`, BI `#4da3ff`, ME `#ffc93c`, WIM `#3ddc84`).
- Koordinatensystem: Pixel des Lageplans aus dem PDF (ca. 1650 × 1170; Karte nutzt x 40–1600, y 130–900).
- `BLK` = Gebäudeblöcke (mit 3D-Schatten), `RM` = Räume `[x,y,w,h,(Stationsnr)]`.
- Gang-Graph: `N` = Knoten, `ROAD` = Gänge, `SPUR` = Stichgang Gang → Station. Station `n` ist automatisch Knoten `s<n>`.
  **Jede Station braucht eine `SPUR` (oder liegt auf einer `ROAD`)**, sonst findet Dijkstra keinen Weg.
- `URL` = Basis-URL für die QR-Codes (GitHub-Pages-Adresse mit abschließendem `/`).

## Architektur `index.html`
- Abschnitte in Lesereihenfolge: `<style>` global → Karte (`<svg id="map">`) → Kopf → Menü (`nav.idx`: Fachrichtung, besuchte Stationen) → Infokarte (`aside.card`) → HUD/Zoom → Toast → `<script>` am Ende, in `{ … }` gekapselt.
- SVG: `#world` (Grundriss, Gänge, Routen; wird per `translate/scale` transformiert) und `#pins` (Marker in **Bildschirmkoordinaten**, damit sie beim Zoomen gleich groß bleiben – wie Blips).
- Zustand: `v={x,y,k}` (Ansicht), `fitK`, `sel` (gewählte Station), `here` (Standort, Start = 1), `wp` (Wegpunkt aktiv), `dep` (Fachrichtungsfilter), `vis` (besuchte Stationen), `goal` (nächste Station nach QR-Scan, für die Route).
- Zentrale Funktionen: `apply()` (Transform + Marker positionieren), `fit()`, `zoomAt()`, `focus(s)`, `select(n)`, `route()`, `path(a,b)` (Dijkstra), `filt()`, `updVis()`, `fromHash()`.
- QR-Einstieg: `#station-N` → `here=N`, **diese** Station wählen (Infokarte), pinke Route zur nächsten Station `N % NS + 1` (`goal`), Toast. Kein automatisches Abhaken (nur per Button „Als besucht markieren“). Reagiert auch auf `hashchange`. Station 18 verweist zurück zum Empfang.
- Persistenz nur `localStorage`, Schlüssel **`tdot-vis-v2`** (immer in `try/catch`). Bei geänderten Stationsnummern Schlüssel hochzählen (`-v3`).
- Pan/Zoom/Pinch per Pointer Events ohne Bibliothek; Klick vs. Ziehen über Bewegungsschwelle 4 px.
- Responsiv: Breakpoint **760 px**. Mobil: Menü hinter ☰-Button rechts oben (auch im Querformat bis 520 px Höhe), Infokarte als kompaktes Bottom-Sheet, Marker etwas kleiner.

## Gestaltung
- Grundfarben: Hintergrund `#07111c`, Text `#eef4fb`, gedämpft `#8fa6bd`, Panels `rgba(8,18,30,.88)`.
- Akzente: Missions-Pink `#ff3d8b` (Route, Wegpunkt, QR-Kopf), Türkis `#2ee6c8` („Du bist hier“, besucht), Gelb `#ffc93c` (Rätsel, Rundgang).
- Schriften: Barlow Condensed (Titel, Labels) + Barlow (Text); Karte über Google Fonts, PDFs über `qr-blaetter/fonts/`.
- Kein eigenes Spiel-Branding verwenden: **keine Original-Icons, Logos oder Schriften von Rockstar/GTA**, nur angelehnter Stil.
- Rätsel-Stationen haben ein gelbes „?“-Badge am Marker.

## QR-Blätter – Regeln
- QR-Inhalt: `URL + "#station-N"`, Fehlerkorrektur **H**, Logo (Pin) in der Mitte mit 17 % Kantenlänge.
  `gen.py` probiert Masken durch, bis der Code mit Logo lesbar ist.
- **Gedruckte Blätter bleiben gültig**, solange URL und Stationsnummern gleich bleiben. Änderungen an `index.html` sind unkritisch.
- Nach dem Erzeugen werden alle Codes automatisch geprüft (`verify.py`, Teil von `build.py`). Nie Blätter drucken, wenn `verify.py` FEHLER meldet.
- Layout A4 hochformatig, 13 mm Rand, Inhalt darf nicht über die Seite laufen. Lange Namen bekommen `h1.long` (38 pt statt 54 pt).

## Setup lokal – ohne Installation, nur Docker
Voraussetzung: Docker Desktop. Python, Chromium usw. stecken im Image (`qr-blaetter/Dockerfile`,
Basis `mcr.microsoft.com/playwright/python:v1.64.1-noble`; muss zur `playwright`-Version in `requirements.txt` passen).

```bash
docker compose run --rm qr      # sync_map → gen (light) → pdf → verify; Ergebnis in qr-blaetter/pdf/
docker compose up web           # Karte lokal: http://localhost:8000/#station-5  (Strg+C beendet)
```
- `qr-blaetter/build.py` ist der eine Einstiegspunkt (bricht beim ersten Fehler ab, Exit-Code ≠ 0 wenn ein QR-Code nicht passt).
- `qr-blaetter/verify.py` prüft alle QR-Codes in den PDFs (pypdfium2 + zxing-cpp, kein poppler nötig).
- Schriften liegen als `.woff2` in `qr-blaetter/fonts/` (SIL Open Font License, `OFL.txt`) – kein npm nötig.
- VS Code: „Dev Containers“-Erweiterung → **Reopen in Container** (`.devcontainer/`). Dann im Terminal direkt `cd qr-blaetter && python build.py`.
- Ohne Docker geht es auch: `pip install -r qr-blaetter/requirements.txt && playwright install chromium && python3 qr-blaetter/build.py`.

## Testen
- Desktop (1440×860) und Handy (390×800) prüfen, jeweils ohne Hash und mit `#station-N` (z. B. 1, 16, 18).
- Mit Playwright Screenshots machen und die Browser-Konsole auf Fehler prüfen (`page.on('pageerror')`).
- Nach dem Push ca. 1 Minute warten, dann die Live-URL am echten Handy testen (iPhone + Android).

## Offene Punkte / bekannte Grenzen
- Grundriss und Koordinaten sind vom PDF **abgezeichnet**, nicht maßstabsgetreu.
- Verbindung Gang bei MSRT (16) / Embedded Systems (17) zum Gang Richtung Empfang ist angenommen – vor Ort prüfen.
- Beschreibung von Station 17 („Mikrocontroller & eingebettete Elektronik“) ist selbst formuliert, nicht aus dem Prospekt.
- 1. Stock (Physik & Chemie, Informatikräume 1 & 2) gibt es nur als Hinweis, nicht als Karte.
- Kein echtes GPS: im Gebäude zu ungenau; der Standort kommt über die QR-Codes.

## Ideen für danach (z. B. Schülerprojekt Softwareentwicklung)
- 1. Stock als zweite Ebene mit Stockwerk-Umschalter.
- Daten in `stations.json` auslagern und per `fetch()` laden statt Python-Sync.
- Georeferenzierung (affine Transformation lat/lon → Kartenpixel) + `navigator.geolocation` für den Außenbereich.
- Statistik am Empfang: wie viele Lösungswörter abgegeben wurden.
