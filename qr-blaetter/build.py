"""Ein Befehl für alles: Karte synchronisieren, Blätter erzeugen, PDFs rendern, QR-Codes prüfen.
Lokal:  python3 build.py          Docker:  docker compose run --rm qr"""
import subprocess, sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
for cmd in (['sync_map.py'], ['gen.py', 'dark'], ['gen.py', 'light'], ['pdf.py'], ['verify.py']):
    print('▸', ' '.join(cmd), flush=True)
    if subprocess.run([sys.executable, os.path.join(HERE, cmd[0]), *cmd[1:]], cwd=HERE).returncode:
        sys.exit(f'Abbruch bei {cmd[0]}')
print('Fertig – PDFs liegen in qr-blaetter/pdf/')
