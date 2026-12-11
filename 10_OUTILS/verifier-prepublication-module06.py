"""Contrôle en lecture seule du contenu indexé ou committé du Module 06."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
import argparse
import io
import json
import posixpath
import re
import subprocess
import sys
import zipfile

def verify(root, revision=None):
    def git(*args):
        return subprocess.check_output(['git', '-C', str(root), *args], stderr=subprocess.PIPE)
    paths = set(path for path in git('ls-tree', '-r', '--name-only', '-z', revision).decode('utf-8').split('\0') if path) if revision else set(path for path in git('ls-files', '-z').decode('utf-8').split('\0') if path)
    def blob(path):
        return git('show', (revision + ':' if revision else ':') + path)
    errors = []
    class Links(HTMLParser):
        def __init__(self):
            super().__init__()
            self.links = []
        def handle_starttag(self, tag, attrs):
            for key, value in attrs:
                if key in ('src', 'href') and value:
                    self.links.append(value)
    html_count = json_count = zip_count = 0
    for path in sorted(paths):
        if re.search(r'(^|/)(\.env(?:\.[^/]*)?|node_modules|\.git|sauvegarde-[^/]+)(/|$)', path) and not path.endswith(('.env.example', '.env.sample')):
            errors.append('Chemin sensible ou temporaire suivi : ' + path)
        if path.endswith('.html'):
            html_count += 1
            parser = Links()
            parser.feed(blob(path).decode('utf-8-sig'))
            for link in parser.links:
                parsed = urlsplit(link)
                if parsed.scheme or parsed.netloc or not parsed.path:
                    continue
                target = posixpath.normpath(posixpath.join(posixpath.dirname(path), unquote(parsed.path)))
                if target not in paths and target.rstrip('/') + '/index.html' not in paths:
                    errors.append(f'Cible absente du versionnement : {path} => {link}')
        elif path.endswith('.json'):
            json_count += 1
            try:
                json.loads(blob(path).decode('utf-8-sig'))
            except (ValueError, UnicodeError) as error:
                errors.append(f'JSON invalide : {path} ({error})')
        elif path.endswith('.zip'):
            zip_count += 1
            try:
                with zipfile.ZipFile(io.BytesIO(blob(path))) as archive:
                    if archive.testzip():
                        errors.append('Archive corrompue : ' + path)
                    for member in archive.namelist():
                        parts = member.replace('\\', '/').split('/')
                        if '..' in parts or any(part in ('.git', '.env', 'node_modules') for part in parts):
                            errors.append(f'Membre inattendu dans {path} : {member}')
            except zipfile.BadZipFile:
                errors.append('Archive illisible : ' + path)
    if errors:
        raise RuntimeError('\n'.join(errors))
    return {'source': revision or 'INDEX', 'fichiers': len(paths), 'html': html_count, 'json': json_count, 'zip': zip_count, 'resultat': 'RÉUSSI', 'limite': 'Liens HTML statiques, JSON et intégrité ZIP ; pas de recette visuelle ni de test des liens externes.'}

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--racine', type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument('--revision', help='Révision Git à contrôler, par exemple HEAD. Sans option : index.')
    args = parser.parse_args()
    try:
        print(json.dumps(verify(args.racine.resolve(), args.revision), ensure_ascii=False, indent=2))
    except Exception as error:
        print(str(error), file=sys.stderr)
        raise SystemExit(1)
