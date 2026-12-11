"""Comparer les ressources GitHub Pages au commit local publié, sans mutation distante."""
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path
from urllib.request import Request, urlopen
import hashlib
import json
import re
import subprocess

ROOT = Path('D:/ATELIERS-Challenge-100-AUTOMNE/ATELIERS-MODULE-06/MODULE06-Challenge-Automne')
REPORT = Path(__file__).resolve().parents[1] / '04_VALIDATION/PUBLICATION-MODULE06-2026-12-11/resultat-http.json'
BASE = 'https://elhisse-clprepas.github.io/module06-Challenge-automne/'
COMMIT = subprocess.check_output(['git', '-C', str(ROOT), 'rev-parse', 'HEAD']).decode().strip()

def blob(path):
    return subprocess.check_output(['git', '-C', str(ROOT), 'show', 'HEAD:' + path])

paths = [
    'index.html', 'parcours-module06.html', 'seance-22.html', 'seance-23.html', 'seance-24.html',
    'reste-a-faire-s22-s23.html', 'assets/data/module06-sessions.json',
    'assets/js/reste-a-faire-s22-s23.js', 'assets/css/reste-a-faire-s22-s23.css',
    '03-MESSAGES-WhatsApp/index.html', '03-MESSAGES-WhatsApp/replay-s21.js',
    '03-MESSAGES-WhatsApp/annonce-s23.js', '03-MESSAGES-WhatsApp/complements-s22-s23.js',
    '02-GUIDES/lecture-workflows-s23/lecture-numerique.html',
    '02-GUIDES/lecture-workflows-s23/lecture.js', '02-GUIDES/lecture-workflows-s23/lecture.css',
    '03-MESSAGES-WhatsApp/lecteur-cercle-des-diamants/index.html',
    '01-SEANCES/complements-s22-s23-2026-12-11/kit-reprise-s22-s23.zip',
]
book = '03-MESSAGES-WhatsApp/lecteur-cercle-des-diamants/'
for asset in re.findall(r'(?:src|href)="\./(assets/[^"]+)"', blob(book + 'index.html').decode('utf-8-sig')):
    paths.append(book + asset)

def check(path):
    expected = blob(path)
    request = Request(BASE + path + '?verification=' + COMMIT, headers={'User-Agent': 'LN-IA-publication-check', 'Cache-Control': 'no-cache'})
    with urlopen(request, timeout=25) as response:
        received = response.read()
        if response.status != 200:
            raise RuntimeError(f'HTTP {response.status} : {path}')
    if received != expected:
        raise RuntimeError('La ressource publiée ne correspond pas au commit attendu : ' + path)
    return {'ressource': path, 'http': 200, 'octets': len(received), 'sha256': hashlib.sha256(received).hexdigest(), 'identique_au_commit': True}

with ThreadPoolExecutor(max_workers=5) as pool:
    results = list(pool.map(check, paths))
report = {'date_reference': '2026-12-11', 'verification_utc': datetime.now(timezone.utc).isoformat(), 'site': BASE, 'commit': COMMIT, 'resultat': 'RÉUSSI', 'ressources': results, 'limite': 'Contrôle HTTP et concordance octet par octet ; rendu visuel et gestes utilisateur non vérifiés.'}
REPORT.parent.mkdir(parents=True, exist_ok=True)
REPORT.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding='utf-8')
print(json.dumps({'site': BASE, 'commit': COMMIT, 'ressources_http_200_identiques': len(results), 'rapport': str(REPORT)}, ensure_ascii=False))
