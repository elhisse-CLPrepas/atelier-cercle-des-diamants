"""Installer les seuls ajouts de préparation Git, avec sauvegarde préalable."""
from pathlib import Path
from datetime import datetime, timezone
import shutil

ROOT = Path('D:/ATELIERS-Challenge-100-AUTOMNE/ATELIERS-MODULE-06/MODULE06-Challenge-Automne')
HERE = Path(__file__).resolve().parent

def main():
    ignore = ROOT / '.gitignore'
    old = ignore.read_text(encoding='utf-8-sig')
    backup = ROOT / '07-RAPPORTS' / ('sauvegarde-preparation-git-' + datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S%fZ'))
    backup.mkdir(parents=True, exist_ok=False)
    shutil.copy2(ignore, backup / '.gitignore')
    additions = '\n# Doubles et journaux d’installation conserves uniquement sur le poste\n/05-AUTEUR-LN-IA.zip\n/07-RAPPORTS/installation-*.json\n'
    if '/05-AUTEUR-LN-IA.zip' not in old:
        ignore.write_text(old.rstrip() + '\n' + additions, encoding='utf-8')
    destination = ROOT / 'outils/verifier-prepublication.py'
    if destination.exists():
        raise FileExistsError(destination)
    shutil.copy2(HERE / 'verifier-prepublication-module06.py', destination)
    report = ROOT / '07-RAPPORTS/PREPARATION-PUSH-DEPLOIEMENT-2026-12-11.md'
    if report.exists():
        raise FileExistsError(report)
    report.write_text('''# Versionnement et préparation du push — Module 06

Point du 11 décembre 2026. Demande du pilote : versionner les changements puis préparer le push et le déploiement sur les pistes GitHub existantes.

## Cible conservée

- Dépôt : https://github.com/elhisse-CLPrepas/module06-Challenge-automne
- Remote : origin, HTTPS, sans réinitialisation du dépôt.
- Branche : main ; référence distante lue avant préparation : f836244242281471c5fbe5344942f259aecd35de.
- Site : https://elhisse-clprepas.github.io/module06-Challenge-automne/
- GitHub Pages : mode legacy, branche main, dossier racine /. Configuration consultée par l’API GitHub le 11 décembre ; état built.

Un push sur main mettra à jour le code distant et déclenchera aussi la publication Pages. Aucun nouveau workflow ni changement d’audience n’est nécessaire pour cette préparation. Le site du Module 06 est statique ; les lecteurs déjà compilés sont embarqués, sans installation npm sur Pages.

## Périmètre du commit

Les évolutions locales incluent les décisions historiques du pilote désormais tracées, le replay S21 et les extensions du Studio, l’annonce S23, le lecteur du Cercle en version de travail, les compléments S22–S23, le guide des workflows, les modèles, les sources documentaires et leurs points d’entrée. Les nouveaux supports gardent le statut de proposition ; le commit n’accorde aucune validation aux participants.

Les sauvegardes, dépendances, environnements et journaux locaux d’installation restent hors Git. Le ZIP du profil auteur à la racine est un double sans lien depuis le site ; il reste sur disque, exclu du commit. Les fichiers publics du profil auteur déjà suivis restent présents.

Les liens d’invitation de groupe repérés dans les ressources du profil auteur et dans une source historique étaient déjà suivis avant cette préparation. Aucun nouveau lien de groupe n’est ajouté aux messages. La recherche de signatures de clés privées et jetons sur les nouveaux textes n’a pas produit de correspondance ; elle reste une recherche ciblée.

## Contrôles à conserver

```powershell
git status --short --branch
git diff --cached --stat
git diff --cached
python outils/verifier-prepublication.py
git -c core.whitespace=-blank-at-eol diff --cached --check
```

Le dernier contrôle conserve les doubles espaces de fin de ligne des documents Markdown, utilisés pour les sauts de ligne et pour préserver les copies sources. Le contrôle normal peut les signaler ; les autres erreurs d’espacement restent à examiner.

Le vérificateur lit les blobs Git de l’index, sans modifier de fichier. Après commit, utiliser `python outils/verifier-prepublication.py --revision HEAD`. Il vérifie les cibles HTML versionnées, les JSON et l’intégrité des ZIP. Il ne vérifie ni la disponibilité des liens externes, ni le rendu des pages, ni les résultats des candidats. Les cinq tests du suivi/Studio et les onze lectures HTTP locales réussies lors de la production restent consignés dans le rapport des compléments. Aucune recette visuelle nouvelle n’est déclarée.

## Préparer le push sans l’exécuter

```powershell
git remote -v
git ls-remote origin refs/heads/main
git push --dry-run origin main
```

Le dry-run vérifie la proposition d’envoi sans changer la branche distante et sans déclencher Pages. Si la branche distante a avancé, examiner la divergence avant toute intégration ; ne pas forcer le push.

## Étape suivante, après décision explicite de publication

```powershell
git status --short --branch
git push origin main
```

Puis vérifier dans les Actions et les paramètres Pages que le déploiement correspond au commit attendu. Contrôler en ligne au minimum l’accueil, reste-a-faire-s22-s23.html, les pages S22/S23, le Studio et ses extensions, le guide numérique des workflows, le lecteur du Cercle et le téléchargement du kit candidat. Comparer une ressource du site au contenu du commit publié si nécessaire.

Le résultat réel du commit, du dry-run et des vérifications finales est rapporté dans la livraison de la session. À ce stade, aucun push effectif ni déploiement nouveau n’est demandé par cette fiche de préparation. Aucun message WhatsApp n’est envoyé.

Sources consultées : AGENTS, état et diff Git, rapport historique de publication du 4 décembre, décision de validation du pack, configuration GitHub Pages et ressources ajoutées. Le .gitignore a été sauvegardé avant modification ; les sauvegardes antérieures du contenu restent dans les dossiers de restauration ignorés.
''', encoding='utf-8')
    print('Préparation installée ; sauvegarde :', backup)

if __name__ == '__main__':
    main()
