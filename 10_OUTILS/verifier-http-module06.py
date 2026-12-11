"""Contrôler la livraison locale par HTTP sans ouvrir de navigateur ni publier."""
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread
from urllib.request import urlopen
import json

ROOT = Path('D:/ATELIERS-Challenge-100-AUTOMNE/ATELIERS-MODULE-06/MODULE06-Challenge-Automne')
OUT = Path(__file__).resolve().parents[1] / '04_VALIDATION/COMPLEMENTS-MODULE06-2026-12-11/controle-http-local.json'

class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass

paths = [
    'reste-a-faire-s22-s23.html',
    'seance-22.html',
    'seance-23.html',
    '03-MESSAGES-WhatsApp/index.html',
    '03-MESSAGES-WhatsApp/complements-s22-s23.js',
    'assets/js/reste-a-faire-s22-s23.js',
    'assets/css/reste-a-faire-s22-s23.css',
    '02-GUIDES/lecture-workflows-s23/lecture-numerique.html',
    '01-SEANCES/complements-s22-s23-2026-12-11/index.html',
    '01-SEANCES/complements-s22-s23-2026-12-11/kit-reprise-s22-s23.zip',
    '01-SEANCES/complements-s22-s23-2026-12-11/03-FICHE-CANDIDAT.html',
]
server = ThreadingHTTPServer(('127.0.0.1', 0), partial(QuietHandler, directory=str(ROOT)))
thread = Thread(target=server.serve_forever, daemon=True)
thread.start()
results = []
try:
    for path in paths:
        with urlopen(f'http://127.0.0.1:{server.server_port}/{path}', timeout=10) as response:
            data = response.read()
            assert response.status == 200 and data, path
            results.append({'ressource': path, 'http': response.status, 'octets': len(data)})
finally:
    server.shutdown()
    server.server_close()
    thread.join(timeout=5)
report = {'date_reference': '2026-12-11', 'resultat': 'RÉUSSI', 'ressources': results, 'rendu_visuel': 'NON TESTÉ', 'serveur_temporaire': 'ARRÊTÉ'}
OUT.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding='utf-8')
print(json.dumps({'ressources_http_200': len(results), 'serveur': 'arrêté', 'rapport': str(OUT)}, ensure_ascii=False))
