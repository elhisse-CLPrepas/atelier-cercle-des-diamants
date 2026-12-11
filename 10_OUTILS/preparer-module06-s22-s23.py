"""Préparer, vérifier puis installer les compléments locaux S22/S23, sans Git distant."""
from pathlib import Path
from datetime import datetime, timezone
from html import escape
from html.parser import HTMLParser
from urllib.parse import unquote, urlsplit
import argparse
import ast
import csv
import hashlib
import io
import json
import re
import shutil
import subprocess
import zipfile

WORKSPACE = Path(__file__).resolve().parents[1]
PARENT = Path('D:/ATELIERS-Challenge-100-AUTOMNE/ATELIERS-MODULE-06')
MODULE = PARENT / 'MODULE06-Challenge-Automne'
STAGE = WORKSPACE / '04_VALIDATION/COMPLEMENTS-MODULE06-2026-12-11'
PAYLOAD = STAGE / 'livraison'
COMPLEMENT = Path('01-SEANCES/complements-s22-s23-2026-12-11')
CONTENT = Path(__file__).parent / 'complements-module06'
ORIGINALS = {}
COPIES = []
OUTPUTS = {}

def sha(data):
    return hashlib.sha256(data).hexdigest()

def put(relative, text):
    relative = str(relative).replace('\\', '/')
    source = MODULE / relative
    if source.exists() and relative not in ORIGINALS:
        ORIGINALS[relative] = sha(source.read_bytes())
    target = PAYLOAD / relative
    target.parent.mkdir(parents=True, exist_ok=True)
    data = text if isinstance(text, bytes) else text.encode('utf-8')
    target.write_bytes(data)
    OUTPUTS[relative] = sha(data)

def read(relative):
    return (MODULE / relative).read_text(encoding='utf-8-sig')

def copy_source(source, relative, usage):
    data = source.read_bytes()
    put(relative, data)
    COPIES.append({'source': source.relative_to(PARENT).as_posix(), 'copie': Path(relative).as_posix(), 'sha256': sha(data), 'usage': usage})

def source_markdown_renderer():
    # Read only two pure rendering functions, without running the external synchronizer.
    tree = ast.parse((PARENT / 'tools/synchroniser-module06.py').read_text(encoding='utf-8-sig'))
    functions = ast.Module(body=[node for node in tree.body if isinstance(node, ast.FunctionDef) and node.name in ('inline', 'markdown')], type_ignores=[])
    import html
    namespace = {'html': html, 're': re}
    exec(compile(functions, '<renderers-read-only>', 'exec'), namespace)
    return namespace['markdown']

def inline(text):
    text = escape(text)
    text = re.sub(r'`([^`]+)`', r'<code>\1</code>', text)
    text = re.sub(r'\*\*([^*]+)\*\*', r'<strong>\1</strong>', text)
    return re.sub(r'\[([^\]]+)\]\(([^)]+)\)', r'<a href="\2">\1</a>', text)

def render(text):
    """Rendu limité aux constructions des nouveaux documents ; aucun HTML brut."""
    lines = text.splitlines()
    parts = []
    i = 0
    while i < len(lines):
        line = lines[i]
        if not line.strip():
            i += 1
            continue
        if line.startswith('```'):
            code = []
            i += 1
            while i < len(lines) and not lines[i].startswith('```'):
                code.append(lines[i])
                i += 1
            parts.append('<pre><code>' + escape('\n'.join(code)) + '</code></pre>')
            i += 1
            continue
        if line.startswith('#'):
            match = re.match(r'^(#{1,5}) (.*)', line)
            if match:
                level = len(match[1])
                parts.append(f'<h{level}>' + inline(match[2]) + f'</h{level}>')
            i += 1
            continue
        if line.startswith('|'):
            rows = []
            while i < len(lines) and lines[i].startswith('|'):
                cells = [cell.strip() for cell in lines[i].strip('|').split('|')]
                if not all(re.fullmatch(r':?-+:?', cell) for cell in cells):
                    rows.append(cells)
                i += 1
            parts.append('<div class="table-wrap"><table><thead><tr>' + ''.join('<th scope="col">' + inline(cell) + '</th>' for cell in rows[0]) + '</tr></thead><tbody>' + ''.join('<tr>' + ''.join('<td>' + inline(cell) + '</td>' for cell in row) + '</tr>' for row in rows[1:]) + '</tbody></table></div>')
            continue
        if line.startswith('- ') or re.match(r'^\d+\. ', line):
            ordered = bool(re.match(r'^\d+\. ', line))
            pattern = r'^\d+\. ' if ordered else r'^- '
            rows = []
            while i < len(lines) and re.match(pattern, lines[i]):
                rows.append('<li>' + inline(re.sub(pattern, '', lines[i])) + '</li>')
                i += 1
            tag = 'ol' if ordered else 'ul'
            parts.append(f'<{tag}>' + ''.join(rows) + f'</{tag}>')
            continue
        paragraph = []
        while i < len(lines) and lines[i].strip() and not re.match(r'^(#|```|\||- |\d+\. )', lines[i]):
            paragraph.append(lines[i])
            i += 1
        parts.append('<p>' + inline(' '.join(paragraph)) + '</p>')
    return '\n'.join(parts)

def page(title, body, prefix='', scripts=''):
    return f'''<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow"><meta name="author" content="Prof. Abderrahman EL HISSE"><title>{escape(title)} · Module 06 · LN-IA</title><link rel="stylesheet" href="{prefix}assets/css/reste-a-faire-s22-s23.css"></head><body><a class="skip" href="#contenu">Aller au contenu</a><header><a href="{prefix}parcours-module06.html"><img src="{prefix}logo-LN-IA.png" width="130" height="65" alt="LAB-NUMÉRIQUE-IA"></a><nav aria-label="Parcours du module"><a href="{prefix}reste-a-faire-s22-s23.html">Reprise S22–S23</a><a href="{prefix}seance-22.html">S22</a><a href="{prefix}seance-23.html">S23</a><a href="{prefix}03-MESSAGES-WhatsApp/index.html">Studio Messages</a></nav></header><main id="contenu">{body}</main><footer>Prof. Abderrahman EL HISSE · LAB-NUMÉRIQUE-IA<br>Complément du 11 décembre 2026 · Proposition à relire · Les validations historiques conservent leur périmètre.</footer>{scripts}</body></html>'''

def validate_payload():
    errors = []
    class Links(HTMLParser):
        def __init__(self):
            super().__init__()
            self.links = []
            self.ids = []
        def handle_starttag(self, tag, attrs):
            attrs = dict(attrs)
            if 'id' in attrs:
                self.ids.append(attrs['id'])
            for key in ('href', 'src'):
                if key in attrs:
                    self.links.append(attrs[key])
    cache = {}
    for relative in OUTPUTS:
        if not relative.endswith('.html'):
            continue
        parser = Links()
        parser.feed((PAYLOAD / relative).read_text(encoding='utf-8-sig'))
        if len(parser.ids) != len(set(parser.ids)):
            errors.append('Identifiants HTML répétés : ' + relative)
        cache[relative] = parser
    def relative_links(parser, relative):
        for link in parser.links:
            split = urlsplit(link)
            if split.scheme or split.netloc or link.startswith(('mailto:', 'data:', 'javascript:')):
                continue
            target = ((Path(relative).parent / unquote(split.path)) if split.path else Path(relative))
            normalized = Path(__import__('os').path.normpath(target)).as_posix()
            if normalized.startswith('../'):
                continue
            if not (PAYLOAD / normalized).exists() and not (MODULE / normalized).exists():
                errors.append(f'Lien absent : {relative} => {link}')
            if split.fragment and normalized in cache and split.fragment not in cache[normalized].ids:
                errors.append(f'Ancre absente : {relative} => {link}')
    for relative, parser in cache.items():
        if relative in ORIGINALS:
            old = Links()
            old.feed(read(relative))
            old_links = set(old.links)
            parser.links = [link for link in parser.links if link not in old_links]
        relative_links(parser, relative)
    for relative in OUTPUTS:
        if relative.endswith('.js') and '/lecture-workflows-s23/' not in relative:
            check = subprocess.run(['node', '--check', str(PAYLOAD / relative)], capture_output=True, text=True)
            if check.returncode:
                errors.append(check.stderr)
    with zipfile.ZipFile(PAYLOAD / COMPLEMENT / 'kit-reprise-s22-s23.zip') as archive:
        if archive.testzip():
            errors.append('Archive du kit corrompue.')
        if len(archive.namelist()) != 9:
            errors.append('Nombre de fichiers inattendu dans le kit.')
    if errors:
        raise RuntimeError('\n'.join(errors))
    simulation = subprocess.run(['node', '--test', str(WORKSPACE / '10_OUTILS/verifier-complements-module06.cjs')], capture_output=True, text=True, encoding='utf-8')
    if simulation.returncode:
        raise RuntimeError(simulation.stdout + simulation.stderr)
    (STAGE / 'tests-suivi-studio.txt').write_text(simulation.stdout, encoding='utf-8')
    return {'liens_des_ajouts': 'RÉUSSI', 'identifiants_html': 'RÉUSSI', 'syntaxe_js': 'RÉUSSI', 'kit_zip_9_fichiers': 'RÉUSSI', 'simulation_suivi_et_studio_5_tests': 'RÉUSSI', 'rendu_visuel': 'NON TESTÉ', 'travaux_candidats': 'NON EXÉCUTÉS'}

def install():
    manifest = json.loads((STAGE / 'manifest.json').read_text(encoding='utf-8'))
    for relative, expected in manifest['outputs'].items():
        source = PAYLOAD / relative
        if sha(source.read_bytes()) != expected:
            raise RuntimeError('Livraison modifiée depuis les contrôles : ' + relative)
        target = MODULE / relative
        if relative in manifest['originals']:
            if not target.exists() or sha(target.read_bytes()) != manifest['originals'][relative]:
                raise RuntimeError('Fichier modifié depuis la préparation : ' + relative)
        elif target.exists():
            raise RuntimeError('Nouveau fichier déjà présent : ' + relative)
    stamp = datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S%fZ')
    backup = MODULE / '07-RAPPORTS' / ('sauvegarde-complements-s22-s23-' + stamp)
    backup.mkdir(parents=True)
    for relative in manifest['originals']:
        target = backup / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(MODULE / relative, target)
    (backup / 'manifest-avant-installation.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding='utf-8')
    for relative in manifest['outputs']:
        target = MODULE / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(PAYLOAD / relative, target)
        if sha(target.read_bytes()) != manifest['outputs'][relative]:
            raise RuntimeError('Empreinte de copie incorrecte : ' + relative)
    report = {'date_reference': '2026-12-11', 'resultat': 'INSTALLÉ ET CONTRÔLÉ PAR EMPREINTES', 'sauvegarde': str(backup), 'fichiers': manifest['outputs'], 'sources': manifest['sources'], 'tests': manifest['tests'], 'validation_complement': 'NON RECUEILLIE', 'git_distant': 'AUCUNE ACTION', 'messages_envoyes': 'AUCUN'}
    report_path = MODULE / '07-RAPPORTS/installation-complements-s22-s23-2026-12-11.json'
    report_path.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding='utf-8')
    print(json.dumps({'installe': str(MODULE), 'fichiers': len(manifest['outputs']), 'sauvegarde': str(backup), 'rapport': str(report_path)}, ensure_ascii=False, indent=2))

def prepare():
    PAYLOAD.mkdir(parents=True, exist_ok=True)
    for document in sorted(CONTENT.glob('*.md')):
        put(COMPLEMENT / document.name, document.read_bytes())
    workshop = {n: PARENT / f'atelier-seance-{n}-ln-ia' for n in (21, 22, 23)}
    selections = {
        21: ['public/ressources/S21-Fiche-candidat.md', 'public/ressources/S21-Relais-S22.md', 'public/ressources/S21-Exercices.md', 'public/ressources/S21-Checklist-et-grille.md'],
        22: ['03-candidat/Fiche-candidat-S22.md', '02-formateur/Conducteur-S22.md', '04-prompts/Prompts-S22.md', '03-candidat/Checklist-grille-S22.md'],
        23: ['public/ressources/S23-Fiche-candidat.md', 'public/ressources/S23-Conducteur-formateur.md', 'public/ressources/S23-Prompts.md', 'public/ressources/S23-Checklist.md', 'public/ressources/Algorithme-Workflow-S23.md', 'public/ressources/journal-workflow-S23.md'],
    }
    for number, paths in selections.items():
        for source in paths:
            copy_source(workshop[number] / source, COMPLEMENT / f'sources/S{number}' / Path(source).name, 'Copie documentaire inchangée ; statut et contexte d’origine conservés.')
    model_root = workshop[22] / '03-candidat/mon-dossier-challenge-module06'
    for source in sorted(model_root.rglob('*.md')):
        copy_source(source, COMPLEMENT / 'modeles-candidat' / source.relative_to(model_root), 'Modèle S22 vierge, à copier sans écraser les traces déjà commencées.')
    model_s23 = {
        '06-workflows/initiation-git-github.md': '# Initiation à Git et GitHub — S23\n\nModèle vierge · PROPOSITION À COMPLÉTER\n\n## Contexte réel\n\nDémonstration observée / essai local exécuté / scénario préparé : à choisir.\n\n## Racine, branche et état S22\n\nÀ renseigner à partir de commandes réellement exécutées.\n\n## Fichier autorisé et exclusions\n\nÀ renseigner sans valeur sensible.\n\n## Diff de travail et index complet\n\nCommandes, sorties et interprétation : à renseigner.\n\n## Commit\n\nStatut : NON RÉALISÉ. Modifier selon le résultat réel : RÉALISÉ / NON RÉALISÉ / BLOQUÉ.\n\nIdentifiant, message et fichiers s’il existe : à renseigner.\n\n## Distant\n\nStatut : NON EXÉCUTÉ dans ce modèle. Décrire la situation réellement observée et les éventuelles actions antérieures.\n\n## Limites et prochaine action\n\nÀ renseigner.\n',
        '07-portfolio/preuve-23-git-github.md': '# Preuve 23 — Git et GitHub\n\nModèle vierge · Aucune réalisation présumée\n\n## Projet et contexte\n\nAlias, date réelle et contexte de la manipulation : à renseigner.\n\n## Besoin et périmètre\n\nÀ renseigner.\n\n## Contrôles\n\n| Commande ou geste | Attendu | Observé | Statut | Trace |\n| --- | --- | --- | --- | --- |\n| À renseigner | À renseigner | À renseigner | NON TESTÉ | À renseigner |\n\n## Index et commit\n\nPérimètre de l’index relu : à renseigner.\n\nCommit : NON RÉALISÉ ; état à actualiser selon le travail réel.\n\n## Statut distant réel\n\nÀ renseigner : distinguer dépôt déjà existant, simple scénario et action nouvellement exécutée.\n\n## Limites et reprise\n\nÀ renseigner.\n\n## Décision humaine\n\nNON RECUEILLIE.\n',
        '06-workflows/plan-workflow-S24.md': '# Préparer le workflow S24\n\nModèle vierge · Séance du lundi 14 décembre 2026\n\n## Besoin et action courte\n\nUne amélioration réalisable en 30 minutes : à renseigner.\n\n## Entrées et fichiers autorisés\n\nÀ renseigner.\n\n## Étapes prévues\n\nLire, cadrer, produire, tester, relire, documenter : adapter au projet.\n\n## Critère de fin\n\nAttendu mesurable et preuve à conserver : à renseigner.\n\n## Décision distante\n\nNon demandée dans ce modèle ; à préciser si nécessaire avant toute action.\n\n## Risque, retour possible et décision du pilote\n\nÀ renseigner.\n',
    }
    for name, text in model_s23.items():
        put(COMPLEMENT / 'modeles-candidat' / name, text)
    kit_readme = '# Kit de reprise S22–S23\n\nModèles vierges au 11 décembre 2026. Aucune validation ni exécution présumée.\n\nCopier dans un dossier candidat libre. Ne pas écraser de pièces existantes. Le README du projet est la seule cible de la mission S22 ; ses traces restent dans le kit pédagogique séparé.\n\nRemplir à partir des commandes et observations réelles. Les cinq modèles S22 proviennent de l’atelier du 7 décembre ; les trois modèles S23 préparent les chemins attendus par sa fiche et son carnet.\n'
    put(COMPLEMENT / 'modeles-candidat/README.md', kit_readme)
    zip_stream = io.BytesIO()
    with zipfile.ZipFile(zip_stream, 'w', zipfile.ZIP_DEFLATED) as archive:
        for source in sorted((PAYLOAD / COMPLEMENT / 'modeles-candidat').rglob('*.md')):
            archive.write(source, source.relative_to(PAYLOAD / COMPLEMENT / 'modeles-candidat').as_posix())
    put(COMPLEMENT / 'kit-reprise-s22-s23.zip', zip_stream.getvalue())

    guide_dir = Path('02-GUIDES/lecture-workflows-s23')
    for name in ('lecture.js', 'lecture.css', 'GUIDE-WORKFLOWS-PRATIQUE-MODULE-06-SEANCE-23-V1-A-VALIDER.md'):
        copy_source(workshop[23] / 'public/ressources/guides' / name, guide_dir / name, 'Ressource du lecteur S23 reprise sans modification.')
    guide_source = workshop[23] / 'public/ressources/guides/lecture-numerique.html'
    guide_html = guide_source.read_text(encoding='utf-8-sig').replace('href="../../index.html#accueil"', 'href="../../reste-a-faire-s22-s23.html"').replace('href="guide-git-github-pages-module06-reference.pdf"', 'href="../guide-git-github-pages-module06-reference.pdf"')
    put(guide_dir / 'lecture-numerique.html', guide_html)
    COPIES.append({'source': guide_source.relative_to(PARENT).as_posix(), 'copie': (guide_dir / 'lecture-numerique.html').as_posix(), 'sha256_source': sha(guide_source.read_bytes()), 'sha256_copie': sha(guide_html.encode()), 'usage': 'Deux liens de navigation adaptés au Module 06 ; texte du guide conservé.'})

    steps = [
        ('s22-racine', 'S22', 'Retrouver la copie S21 et l’état initial', 'Montrer racine, README suivi ou non suivi, index et référence avant modification.', '01-REPRISE-S22.html'),
        ('s22-demande', 'S22', 'Conserver la demande, le plan et la correction', 'Compléter dossier de mission et prompt-et-reponse-S22.md, avec les sources réellement lues.', '01-REPRISE-S22.html'),
        ('s22-tests', 'S22', 'Vérifier le README et le résultat', 'Renseigner attendu, observé et statut pour les liens, le lancement et le diff.', '03-FICHE-CANDIDAT.html'),
        ('s22-preuve', 'S22', 'Documenter le commit local et les cinq traces', 'Relire tout l’index. Noter le commit réel ou la cause du statut NON RÉALISÉ / BLOQUÉ.', '05-GRILLE-CLOTURE.html'),
        ('s23-etat', 'S23', 'Lire le dépôt repris et ses deux diffs', 'Distinguer disque, index, commit, distant et publication ; reprendre le même dépôt.', '02-CONDUCTEUR-S23.html'),
        ('s23-local', 'S23', 'Expliquer le cycle local et les exclusions', 'Situer le contexte : démonstration observée, essai exécuté ou scénario préparé.', '04-WORKFLOW-ET-GITHUB.html'),
        ('s23-scenario', 'S23', 'Préparer le scénario GitHub', 'Décrire branche, push, PR, revue et livraison sans les déclarer réalisés.', '04-WORKFLOW-ET-GITHUB.html'),
        ('s23-relais', 'S23', 'Préparer la preuve 23 et le relais S24', 'Remplir les trois pièces, signaler les limites et choisir une action courte pour le 14 décembre.', '03-FICHE-CANDIDAT.html'),
    ]
    buffer = io.StringIO(newline='')
    writer = csv.writer(buffer, delimiter=';')
    writer.writerow(['id', 'seance', 'action', 'statut_declare', 'preuve', 'observation', 'date_reelle', 'decision_pilote'])
    for ident, number, title, hint, guide in steps:
        writer.writerow([ident, number, title, 'A_FAIRE', '', '', '', 'NON_RECUEILLIE'])
    put(COMPLEMENT / 'suivi-reste-a-faire.csv', buffer.getvalue())
    for name in ('suivi.js', 'style.css'):
        target = 'assets/js/reste-a-faire-s22-s23.js' if name == 'suivi.js' else 'assets/css/reste-a-faire-s22-s23.css'
        put(target, (CONTENT / name).read_bytes())

    # New material has its own status; legacy validated sections retain their status.
    section = '''<section id="complements-11-decembre" class="module-panel"><p class="eyebrow">MISE À JOUR DU 11 DÉCEMBRE · PROPOSITION À RELIRE</p><h2>Reprendre S22 et préparer S23 avec les ateliers enrichis</h2><p>Retrouvez le parcours pratique, les cinq traces S22, les modèles S23 et le guide des workflows. S23 : 19 h, heure de Marrakech, selon l’atelier fourni. Le socle reste local ; les étapes GitHub sont étudiées comme un scénario distinct.</p><p><a class="button button-primary" href="reste-a-faire-s22-s23.html">Ouvrir le reste à faire S22–S23</a> · <a href="02-GUIDES/lecture-workflows-s23/lecture-numerique.html">Lire le guide des workflows</a></p><p>Les états de réalisation restent à renseigner par les participants. Aucun nouveau résultat ni validation n’est présumé.</p></section>'''
    renderer = source_markdown_renderer()
    new_contents = {}
    for number in (22, 23):
        text = read(f'contenus/seance-{number}.md')
        if number == 22:
            old = re.search(r'(## 5\. Déroulé conseillé\n)(.*?)(\n## 6\.)', text, re.S)
            if not old:
                raise RuntimeError('Déroulé S22 non reconnu.')
            schedule = '\nSocle actualisé à partir du conducteur S22 fourni ; 30 minutes supplémentaires restent facultatives.\n\n| Temps | Activité | Résultat |\n| --- | --- | --- |\n| 0–10 min | Confirmer la copie et la référence S21 | Racine et état initial |\n| 10–25 min | Lire le projet | Faits et hypothèses |\n| 25–40 min | Cadrer et relire le plan | Périmètre README |\n| 40–60 min | Modifier et tester | Observations réelles |\n| 60–75 min | Relire tout l’index et commit autorisé | Trace locale |\n| 75–90 min | Remplir les cinq pièces et le relais | Preuve et limites |\n| 90–120 min | Approfondissement facultatif | Corrections et relecture croisée |\n'
            text = text[:old.start(2)] + schedule + text[old.end(2):]
            text = text.replace('le commit local ou le statut `NON TESTÉ` avec sa cause', 'le commit local ou le statut `NON RÉALISÉ` / `BLOQUÉ` avec sa cause')
        else:
            timetable = re.search(r'(## 6\. Déroulé conseillé\n)(.*?)(\n## 7\.)', text, re.S)
            if not timetable:
                raise RuntimeError('Déroulé S23 non reconnu.')
            schedule = '\nSocle local actualisé à partir du conducteur S23 fourni.\n\n| Temps | Activité | Résultat |\n| --- | --- | --- |\n| 0–10 min | Reprise S22 | État et pièces situés |\n| 10–20 min | Cinq espaces du projet | Différences expliquées |\n| 20–30 min | Périmètre et exclusions | Points à préserver |\n| 30–45 min | Statut, historique et deux diffs | Observations réelles |\n| 45–60 min | Algorithme et cadrage | Tâche et contrôle attendu |\n| 60–80 min | Cycle local observé ou exécuté | Contexte et commit réel s’il existe |\n| 80–90 min | Preuve 23 et relais S24 | Trois pièces préparées |\n| 90–120 min | Lecture facultative du scénario GitHub | Étapes distantes comprises, non exécutées |\n'
            text = text[:timetable.start(2)] + schedule + text[timetable.end(2):]
            old = re.search(r'## 9\. Démonstration GitHub contrôlée.*?(?=\n## 10\.)', text, re.S)
            if not old:
                raise RuntimeError('Section GitHub S23 non reconnue.')
            text = text[:old.start()] + '''## 9. Lecture du scénario GitHub contrôlé

Mise à jour du 11 décembre : le périmètre de l’atelier S23 fourni retient une démonstration locale. Le parcours distant de l’ancien support est conservé dans les sauvegardes ; il n’est pas une consigne d’exécution du socle actuel.

Préparer le scénario : nommer le dépôt et la branche, expliquer les droits et la visibilité, décrire les contrôles avant partage, puis situer push, pull request, revue, fusion et release. Une publication GitHub Pages constitue une décision distincte.

Ces étapes ne sont pas exécutées par le présent support. Ne pas créer de remote, de dépôt distant ni de push pour remplir une preuve. Les actions réelles antérieures restent décrites comme telles dans le dossier candidat.
''' + text[old.end():]
            text = text.replace('GitHub privé en démonstration', 'Lecture du scénario GitHub')
            text = text.replace('- créer une branche courte ;', '- étudier une branche courte ;').replace('- ouvrir une issue décrivant une amélioration ;', '- préparer une issue décrivant une amélioration ;')
        text += f'''\n\n## Complément du 11 décembre 2026 — reprise et preuves

Statut du complément : PROPOSITION À RELIRE, distincte de la validation historique du pack.

Consulter le parcours reste-a-faire-s22-s23.html, la fiche candidat et le dossier 01-SEANCES/complements-s22-s23-2026-12-11/. Les copies des ateliers S21, S22 et S23 y conservent leur provenance.

S22 demande cinq traces : dossier-atelier-vscode-codex.md, prompt-et-reponse-S22.md, journal-decisions.md, rapport-apres-action-S22.md et preuve-22-atelier-numerique.md. Les traces restent dans le kit candidat séparé ; le projet S22 autorise uniquement README.md. S23 prépare initiation-git-github.md, preuve-23-git-github.md et plan-workflow-S24.md.

S23 : vendredi 11 décembre, 19 h, heure de Marrakech, selon le README, la fiche et le conducteur de l’atelier fourni. Les tests, commits et décisions candidats restent à renseigner à partir des faits réels.
'''
        put(f'contenus/seance-{number}.md', text)
        new_contents[number] = text
        document = read(f'seance-{number}.html')
        rendered, toc = renderer(text)
        document, count = re.subn(r'<article id="atelier">.*?</article>', lambda _: '<article id="atelier">' + rendered + '</article>', document, count=1, flags=re.S)
        if count != 1:
            raise RuntimeError('Article de séance absent.')
        aside = '<aside class="module-toc"><h2>Dans cette séance</h2><a href="#preparer">Préparer</a><a href="#complements-11-decembre">Reprise du 11 décembre</a>' + ''.join(f'<a href="#{ident}">{escape(title)}</a>' for ident, title in toc) + '<a href="#ressources">Documents et preuve</a></aside>'
        document = re.sub(r'<aside class="module-toc">.*?</aside>', lambda _: aside, document, count=1, flags=re.S)
        document = document.replace('<section id="preparer">', section + '<section id="preparer">', 1)
        put(f'seance-{number}.html', document)
    for relative in ('index.html', 'parcours-module06.html'):
        document = read(relative)
        if '</main>' not in document:
            raise RuntimeError('Balise main absente : ' + relative)
        put(relative, document.replace('</main>', section + '</main>', 1))

    config = json.loads(read('assets/data/module06-sessions.json'))
    s22 = next(row for row in config['sessions'] if row['numero'] == 22)
    s23 = next(row for row in config['sessions'] if row['numero'] == 23)
    for name in ('06-workflows/prompt-et-reponse-S22.md', '06-workflows/rapport-apres-action-S22.md'):
        if name not in s22['livrables']:
            s22['livrables'].append(name)
    s23['horaire'] = '19 h 00 · Heure de Marrakech'
    s23['preparation'] = 'Le même dépôt local S22, son README, ses cinq traces et son historique ; distinguer démonstration observée, essai local exécuté et scénario GitHub préparé.'
    if '06-workflows/plan-workflow-S24.md' not in s23['livrables']:
        s23['livrables'].append('06-workflows/plan-workflow-S24.md')
    put('assets/data/module06-sessions.json', json.dumps(config, ensure_ascii=False, indent=2) + '\n')
    for number, session_data in ((22, s22), (23, s23)):
        relative = f'seance-{number}.html'
        document = (PAYLOAD / relative).read_text(encoding='utf-8')
        paths = escape('\n'.join(session_data['livrables']))
        document, count = re.subn(r'(<section id="ressources"><h2>Livrables et documents</h2><pre><code>).*?(</code></pre>)', lambda match: match[1] + paths + match[2], document, count=1, flags=re.S)
        if count != 1:
            raise RuntimeError('Liste des livrables non reconnue : ' + relative)
        put(relative, document)

    message22 = '''✍️ *REPRISE S22 — PRÉPARER S23*
Challenge 100 Jours · Module 06 · Point du vendredi 11 décembre 2026

Bonjour à toutes et à tous,

Reprenez votre copie S21 et le travail du lundi 7 décembre. Vérifiez le README amélioré, vos tests, le diff et le statut réel du commit local.

Préparez les cinq traces : dossier de mission, demande et réponses, journal de décisions, rapport après action et preuve 22. Si une étape manque, indiquez la cause et la prochaine action. Aucun résultat ne doit être reconstitué de mémoire comme une réussite certaine.

Pour S23, apportez le même dépôt et une question précise. Nous poursuivrons la lecture de l’index, de l’historique et du workflow.

Prof. Abderrahman EL HISSE
LAB-NUMÉRIQUE-IA · LN-IA
'''
    message23 = '''⏰ *S23 — GIT, GITHUB ET WORKFLOWS*
Challenge 100 Jours · Module 06
Vendredi 11 décembre 2026 · 19 h 00 · Heure de Marrakech

Bonjour à toutes et à tous,

Préparez votre dépôt S22, son README, vos cinq traces et vos questions. Nous distinguerons fichiers sur disque, index, commit, dépôt distant et site publié.

Le socle pratique reste local : lecture du statut, des exclusions, des différences et du commit autorisé. Nous étudierons ensuite le scénario GitHub : branche, push, pull request, revue et livraison, sans confondre préparation et exécution.

À la fin, préparez votre preuve 23 et une action courte pour S24, lundi 14 décembre. Une démonstration observée doit rester identifiée comme telle.

Prof. Abderrahman EL HISSE
LAB-NUMÉRIQUE-IA · LN-IA
'''
    messages = []
    for number, kind, text in ((22, 'suivi', message22), (23, 'rappel', message23)):
        filename = f'message-reprise-S{number}-2026-12-11.md'
        put('03-MESSAGES-WhatsApp/' + filename, text)
        messages.append({'seance': f'S{number}', 'type': kind, 'file': filename, 'title': f'S{number} · Reprise du 11 décembre — complément', 'text': text.strip()})
    extension = ''''use strict';
// Mise à jour ciblée après les extensions historiques, sans remplacer les brouillons.
(() => {
  const updates = ''' + json.dumps([s22, s23], ensure_ascii=False) + ''';
  for (const updated of updates) {
    const current = window.LNIA_MODULE06.sessions.find(item => item.numero === updated.numero);
    if (current) Object.assign(current, updated);
  }
  const additions = ''' + json.dumps(messages, ensure_ascii=False) + ''';
  for (const message of additions) {
    if (!window.LNIA_MESSAGES.some(item => item.file === message.file)) window.LNIA_MESSAGES.push(message);
  }
})();
'''
    put('03-MESSAGES-WhatsApp/complements-s22-s23.js', extension)
    studio = read('03-MESSAGES-WhatsApp/index.html')
    studio = studio.replace('<script src="studio-core.js">', '<script src="complements-s22-s23.js"></script><script src="studio-core.js">', 1)
    studio = studio.replace('<section id="catalogue">', '<section><h2>Reprise S22 et préparation S23</h2><p>Les deux nouveaux messages sont disponibles dans la bibliothèque de la séance correspondante. Les brouillons existants restent conservés.</p><a href="../reste-a-faire-s22-s23.html">Ouvrir le parcours et les modèles</a></section><section id="catalogue">', 1)
    put('03-MESSAGES-WhatsApp/index.html', studio)
    put('03-MESSAGES-WhatsApp/README.md', read('03-MESSAGES-WhatsApp/README.md') + '\n\n## Compléments S22–S23 du 11 décembre\n\nL’extension complements-s22-s23.js ajoute un message de reprise S22 et un rappel S23. Elle complète les cinq traces S22 et reprend 19 h, heure de Marrakech, pour S23 d’après l’atelier fourni. Elle doit rester chargée après replay-s21.js et avant studio-core.js et studio.js. Elle ne remplace ni l’annonce S23 enrichie ni les brouillons du navigateur. Les champs déjà personnalisés d’un brouillon restent à relire manuellement. Aucun message n’est envoyé. Le parcours reste-a-faire-s22-s23.html relie les documents et les modèles.\n')

    # Portable index: no fetch, no package installation, and no hardcoded user result.
    cards = []
    for ident, number, title, hint, guide in steps:
        cards.append(f'''<article class="task" data-task="{ident}"><p class="eyebrow">{number}</p><h3>{escape(title)}</h3><p>{escape(hint)}</p><a href="{COMPLEMENT.as_posix()}/{guide}">Lire la consigne</a><label for="status-{ident}">Avancement déclaré</label><select id="status-{ident}" data-status><option value="A_FAIRE">À faire</option><option value="EN_COURS">En cours</option><option value="TERMINE">Terminé, selon ma déclaration</option><option value="BLOQUE">Bloqué</option></select><label for="note-{ident}">Observation et référence de preuve</label><textarea id="note-{ident}" data-note rows="3" maxlength="4000" placeholder="Commande réellement menée, fichier de preuve, point à reprendre…"></textarea></article>''')
    document_title = lambda path: path.read_text(encoding='utf-8-sig').splitlines()[0].lstrip('# ').strip()
    files_links = ''.join(f'<li><a href="{COMPLEMENT.as_posix()}/{path.stem}.html">{escape(document_title(path))}</a> · <a href="{COMPLEMENT.as_posix()}/{path.name}" download>Markdown</a></li>' for path in sorted(CONTENT.glob('*.md')))
    body = f'''<section class="hero"><p class="eyebrow">CHALLENGE 100 JOURS · POINT AU VENDREDI 11 DÉCEMBRE 2026</p><h1>Reprendre S22.<br><em>Préparer S23.</em></h1><p class="lead">Du README vérifié au workflow compris : retrouver les traces, expliquer les changements et préparer la suite.</p><p><strong>S23 : 19 h 00 · Heure de Marrakech</strong>, selon l’atelier fourni. S22 : lundi 7 décembre, horaire non documenté. S24 : lundi 14 décembre.</p><p class="notice">Nouveau complément à relire. Les travaux candidats et les décisions du pilote restent à renseigner. Le socle S23 est local ; les étapes GitHub sont étudiées sous forme de scénario.</p><div class="actions"><a class="button" href="{COMPLEMENT.as_posix()}/kit-reprise-s22-s23.zip" download>Télécharger les modèles</a><a class="button secondary" href="02-GUIDES/lecture-workflows-s23/lecture-numerique.html">Lire les workflows</a><a href="#suivi">Ouvrir mon suivi</a></div></section><section><h2>Les supports réunis</h2><div class="resource-grid"><article><h3>Consignes et clôture</h3><ul>{files_links}</ul></article><article><h3>Sources et pièces</h3><p><a href="{COMPLEMENT.as_posix()}/index.html">Ouvrir le dossier documentaire</a></p><p><a href="{COMPLEMENT.as_posix()}/SOURCES.html">Provenance des trois ateliers</a></p><p><a href="{COMPLEMENT.as_posix()}/suivi-reste-a-faire.csv" download>Suivi vierge CSV</a></p><p><a href="03-MESSAGES-WhatsApp/index.html">Préparer les messages S22/S23</a></p></article></div></section><section id="suivi"><h2>Mon reste à faire</h2><p>Les huit étapes commencent à « À faire ». Leur avancement est votre déclaration ; il ne vaut pas validation pédagogique. Ne renseignez aucun nom de participant, secret ou donnée personnelle dans cet espace.</p><p id="suivi-summary" role="status"></p><div class="actions"><button id="export-json">Sauvegarder mon suivi JSON</button><button id="export-md" class="secondary">Exporter mon bilan Markdown</button><label class="import">Reprendre un suivi JSON<input id="import-json" type="file" accept="application/json,.json"></label></div><p id="storage-status" role="status"></p><div class="tasks">{''.join(cards)}</div><p id="import-status" role="status" aria-live="polite"></p></section><section><h2>La prochaine décision appartient au pilote</h2><p>Relire les cinq traces S22 et les trois pièces S23. Noter les tests non réalisés, le statut exact du commit et le point à reprendre. Une démonstration observée n’est pas une manipulation candidat.</p><p><a href="{COMPLEMENT.as_posix()}/05-GRILLE-CLOTURE.html">Ouvrir la grille qualitative</a> · <a href="seance-24.html">Préparer S24</a></p></section>'''
    put('reste-a-faire-s22-s23.html', page('Reprendre S22 et préparer S23', body, scripts='<script src="assets/js/reste-a-faire-s22-s23.js"></script>'))

    sources_md = '# Sources consultées et copies sélectionnées\n\nConsultation locale : 11 décembre 2026. Les sources et leurs validations d’origine ne sont pas modifiées. Les copies sont documentaires et ne démontrent aucun résultat candidat. Les parcours interactifs des ateliers frères restent des livraisons distinctes ; les sources Vite, présentations et documents originaux ne sont pas régénérés.\n\n| Source locale, relative à ATELIERS-MODULE-06 | Copie dans ce dossier commun | Usage |\n| --- | --- | --- |\n'
    for record in COPIES:
        sources_md += f"| {record['source']} | {record['copie']} | {record['usage']} |\n"
    sources_md += '\n## Décisions éditoriales\n\nL’horaire S23 de 19 h est repris du README, de la fiche et du conducteur de l’atelier fourni ; l’ancien calendrier commun laissait le champ vide. Le socle est aligné sur la source S23 la plus récente : cycle local et lecture du scénario distant. Le parcours historique de partage distant est sauvegardé avant modification. Le nouveau complément est à relire ; aucune validation du pack ou des candidats n’est créée.\n\nLes affiches, PowerPoint, PDF et Word originaux des ateliers ne sont pas modifiés. La synthèse constitue un complément distinct, sans prétendre que ces exports ont été régénérés.\n'
    put(COMPLEMENT / 'SOURCES.md', sources_md)
    put(COMPLEMENT / 'MANIFESTE-SOURCES.json', json.dumps(COPIES, ensure_ascii=False, indent=2))
    put(COMPLEMENT / 'SOURCES.html', page('Sources des ateliers', render(sources_md), prefix='../../'))
    source_links = ''.join(f'<li><a href="sources/S{number}/{Path(source).name}">{escape(Path(source).name)}</a></li>' for number, paths in selections.items() for source in paths)
    dossier_links = ''.join(f'<li><a href="{path.stem}.html">{escape(document_title(path))}</a> · <a href="{path.name}" download>Markdown</a></li>' for path in sorted(CONTENT.glob('*.md')))
    for document in sorted(CONTENT.glob('*.md')):
        text = document.read_text(encoding='utf-8-sig')
        # Browser links should lead to rendered complementary documents.
        html = render(text)
        html = re.sub(r'href="(0[0-5]-[^"/]+)\.md"', r'href="\1.html"', html)
        put(COMPLEMENT / (document.stem + '.html'), page(document.stem, html, prefix='../../'))
    put(COMPLEMENT / 'index.html', page('Dossier complémentaire S22–S23', f'<section><h1>Les pièces pour poursuivre</h1><p>Complément du 11 décembre 2026 · Proposition à relire.</p><h2>Parcours et contrôles</h2><ul>{dossier_links}</ul><p><a href="kit-reprise-s22-s23.zip" download>Modèles vierges en ZIP</a> · <a href="suivi-reste-a-faire.csv" download>Suivi vierge CSV</a> · <a href="SOURCES.html">Sources et périmètre</a></p><h2>Documents copiés des ateliers</h2><p>Les fichiers ci-dessous gardent leurs contenus et statuts d’origine. Le journal fictif reste une trace de démonstration antérieure, sans exécution nouvelle.</p><ul>{source_links}</ul><p><a href="../../02-GUIDES/lecture-workflows-s23/lecture-numerique.html">Guide numérique des workflows</a></p></section>', prefix='../../'))

    put('README.md', read('README.md') + f'\n\n## Complément pratique S22–S23 — point du 11 décembre 2026\n\nOuvrir [Reprendre S22 et préparer S23](reste-a-faire-s22-s23.html). Cette nouvelle livraison relie les ateliers S21, S22 et S23, réunit les ressources choisies et prépare les modèles manquants. Elle ne modifie pas la portée des validations antérieures.\n\nS22 : compléter les cinq traces de l’atelier autonome et expliquer le commit local réel. S23 : vendredi 11 décembre à 19 h, heure de Marrakech, selon son atelier fourni ; socle local puis lecture du scénario GitHub. Les actions distantes, la PR et la publication ne sont pas exécutées par ce complément. Le calendrier conserve S24 au 14 décembre.\n\nLe suivi commence vierge, mémorise ses déclarations dans le navigateur si possible et exporte JSON ou Markdown. Il ne contient aucune donnée candidat et ne valide aucune compétence. Les modèles sont à copier dans un emplacement libre ; le projet candidat existant ne doit pas être écrasé. Les horodatages de reprise restent les dates réelles du travail.\n\nVoir [le dossier complémentaire]({COMPLEMENT.as_posix()}/index.html), [les sources]({COMPLEMENT.as_posix()}/SOURCES.html) et [le rapport de production](07-RAPPORTS/rapport-complements-s22-s23-2026-12-11.md). Les ateliers frères, leurs dépôts et leurs publications restent inchangés.\n')
    put('SYNCHRONISATION.md', read('SYNCHRONISATION.md') + '\n\n## Complément S22–S23 du 11 décembre\n\nLes sources actives contenus/seance-22.md, contenus/seance-23.md et assets/data/module06-sessions.json sont enrichies. Le complément autonome est dans 01-SEANCES/complements-s22-s23-2026-12-11/ ; la page reste-a-faire-s22-s23.html utilise son propre suivi local, sans modifier les carnets des ateliers ni ceux du Studio.\n\nUne régénération générale par l’ancien outil peut retirer les cartes d’accès, les pieds de page auteur et les extensions du Studio. Après régénération, rétablir les points d’entrée vers reste-a-faire-s22-s23.html et conserver dans cet ordre messages-data.js, replay-s21.js, annonce-s23.js si présent, complements-s22-s23.js, studio-core.js et studio.js. Conserver aussi les extensions UI en fin de page. Ne pas réattribuer automatiquement une validation aux ajouts. Le lecteur du Cercle déjà intégré reste distinct du guide des workflows.\n\nLes sources, empreintes et arbitrages figurent dans le dossier complémentaire. La source du générateur de cette livraison est conservée dans outils/preparer-module06-s22-s23.py à titre de traçabilité ; elle utilise les chemins de l’atelier de production et ne doit pas être exécutée comme un synchroniseur portable après livraison. Pour une prochaine révision, modifier les contenus actifs, relire les modèles et refaire les contrôles avant toute publication.\n')
    ignore = read('.gitignore')
    if '07-RAPPORTS/sauvegarde-*/' not in ignore:
        put('.gitignore', ignore.rstrip() + '\n\n# Sauvegardes locales des integrations, hors publication\n07-RAPPORTS/sauvegarde-*/\n')
    put('outils/preparer-module06-s22-s23.py', Path(__file__).read_bytes())
    for document in sorted(CONTENT.iterdir()):
        if document.is_file():
            put('outils/complements-module06/' + document.name, document.read_bytes())
    tests = validate_payload()
    report = f'''# Production du complément S22–S23 — 11 décembre 2026

Mandat : poursuivre le dossier Module 06 et produire le reste à faire S22/S23 en intégrant les ateliers S21, S22 et S23 fournis. Le périmètre s’arrête au vendredi 11 ; S24 reste un relais au 14 décembre.

Résultats préparés : page de suivi locale avec sauvegarde et import/export, six documents de consignes et clôture en Markdown et HTML, copies sélectionnées des trois ateliers, kit vierge de neuf fichiers dont cinq modèles S22 et trois S23, guide numérique des workflows, calendrier et contenus actifs mis en cohérence, deux messages ajoutés à la bibliothèque commune sans envoi.

Les anciennes consignes S23 de démonstration distante sont remplacées dans le contenu actif par la lecture du scénario, conformément au périmètre de l’atelier S23 fourni. Le conducteur S22 est calibré à 90 minutes plus 30 facultatives. Le JSON commun reprend l’horaire S23 de 19 h à Marrakech et ses trois pièces, ainsi que les cinq traces S22. Les statuts historiques validés restent conservés ; le nouveau complément demeure PROPOSITION À RELIRE.

Le module contenait déjà des modifications non committées. Elles sont préservées et les fichiers concernés sont contrôlés par empreinte avant installation. Toute modification concurrente interdit leur remplacement automatique. Chaque fichier existant remplacé est sauvegardé dans un sous-dossier daté de 07-RAPPORTS/ avant copie ; le rapport JSON d’installation indique son chemin exact.

Sources consultées : instructions AGENTS, README, calendrier, contenus et Studio du Module 06 ; sources sélectionnées des trois ateliers, décrites dans le registre du complément et son manifeste SHA256. Aucune donnée candidat, aucun résultat individuel, aucune validation ni aucun identifiant de commit candidat inventé. Aucun atelier frère ou source historique n’est modifié. Les versions PDF/PPTX/Word ne sont pas rééditées : les ajouts sont des compléments distincts.

Tests de préparation : {json.dumps(tests, ensure_ascii=False)}. Les contrôles de liens portent sur les nouvelles pages et les liens ajoutés aux pages existantes ; les défauts préexistants éventuels ne sont pas déclarés corrigés. Le guide de lecture garde son texte ; seuls ses deux liens de retour et PDF sont adaptés. Les commandes Git figurant dans les consignes ne sont pas exécutées sur un projet candidat. Les démonstrations des ateliers ne sont pas rejouées.

Installation hors de l’espace de travail soumise au mécanisme système d’autorisation. Aucun envoi WhatsApp, commit, push, déploiement ni modification système. Prochaine action utile : ouvrir le parcours, vérifier le rendu et les exports, relire les consignes avec le pilote puis compléter les preuves à partir des gestes réellement effectués.
'''
    put('07-RAPPORTS/rapport-complements-s22-s23-2026-12-11.md', report)
    tests = validate_payload()
    manifest = {'date': '2026-12-11', 'originals': ORIGINALS, 'outputs': OUTPUTS, 'sources': COPIES, 'tests': tests}
    (STAGE / 'manifest.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding='utf-8')
    print(json.dumps({'preparation': str(PAYLOAD), 'fichiers': len(OUTPUTS), 'copies_documentaires': len(COPIES), 'existants_a_sauvegarder': len(ORIGINALS), 'tests': tests}, ensure_ascii=False, indent=2))

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--installer', action='store_true')
    args = parser.parse_args()
    install() if args.installer else prepare()
