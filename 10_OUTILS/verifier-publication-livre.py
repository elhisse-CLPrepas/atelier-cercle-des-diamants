"""Vérifier le site du livre et son commit déployé, sans modification distante."""
from concurrent.futures import ThreadPoolExecutor
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlsplit
from urllib.request import Request, urlopen
import hashlib
import json
import subprocess

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / 'mini-site/dist'
BASE = 'https://elhisse-clprepas.github.io/atelier-cercle-des-diamants/'
COMMIT = subprocess.check_output(['git', '-C', str(ROOT), 'rev-parse', 'HEAD']).decode().strip()

def get(path):
    request = Request(urljoin(BASE, path) + '?verification=' + COMMIT, headers={'User-Agent': 'LN-IA-publication-check', 'Cache-Control': 'no-cache'})
    with urlopen(request, timeout=30) as response:
        data = response.read()
        if response.status != 200:
            raise RuntimeError(f'HTTP {response.status} : {path}')
    return data

marker = json.loads(get('deploiement.json'))
if marker.get('commit') != COMMIT:
    raise RuntimeError('Le commit publié ne correspond pas à HEAD : ' + str(marker.get('commit')))
if marker.get('repository') != 'elhisse-CLPrepas/atelier-cercle-des-diamants':
    raise RuntimeError('Le marqueur désigne un autre dépôt.')

class Assets(HTMLParser):
    def __init__(self):
        super().__init__()
        self.paths = []
    def handle_starttag(self, tag, attrs):
        for key, value in attrs:
            if key in ('src', 'href') and value and urlsplit(value).path.startswith('./assets/'):
                self.paths.append(urlsplit(value).path.removeprefix('./'))

parser = Assets()
parser.feed((DIST / 'index.html').read_text(encoding='utf-8-sig'))
paths = ['index.html', *parser.paths]
# The cover is imported by the JS bundle rather than a literal HTML img tag.
paths.extend(path.relative_to(DIST).as_posix() for path in (DIST / 'assets').glob('*.png'))

def check(path):
    received = get(path)
    expected = (DIST / path).read_bytes()
    # Git checkout and HTML generation can use CRLF on Windows and LF on Linux.
    text = Path(path).suffix in ('.html', '.css', '.js')
    comparable_received = received.replace(b'\r\n', b'\n') if text else received
    comparable_expected = expected.replace(b'\r\n', b'\n') if text else expected
    if comparable_received != comparable_expected:
        raise RuntimeError('La ressource ne correspond pas à la compilation locale : ' + path)
    return {'ressource': path, 'http': 200, 'octets': len(received), 'sha256': hashlib.sha256(received).hexdigest(), 'comparaison': 'fins_de_ligne_normalisees' if text else 'octets', 'identique_a_la_compilation': True}

with ThreadPoolExecutor(max_workers=4) as pool:
    resources = list(pool.map(check, paths))
report = {'site': BASE, 'commit': COMMIT, 'run_id': marker.get('run_id'), 'resultat': 'RÉUSSI', 'ressources': resources, 'limite': 'Contrôle HTTP, marqueur et ressources ; rendu visuel et gestes utilisateur non vérifiés.'}
# Runtime receipt remains next to the ignored local build; no extra deployment is triggered.
(DIST / 'verification-publication.json').write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding='utf-8')
print(json.dumps(report, ensure_ascii=False, indent=2))
