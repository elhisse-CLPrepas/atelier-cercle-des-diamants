# Reprendre et clôturer le travail S22

Point de reprise au vendredi 11 décembre 2026 · PROPOSITION À RELIRE

La séance du lundi 7 décembre vise une amélioration limitée du README de la copie préparée en S21, jusqu’au commit local contrôlé. Si une étape n’a pas été effectuée, elle reste à réaliser ; une démonstration vue ne la remplace pas.

## Avant de modifier

Retrouver l’inventaire S21, l’arborescence commentée, la convention et la preuve 21. Montrer la racine du projet dans VS Code, le README et les consignes applicables. Garder à part les sources d’origine et le kit des traces pédagogiques.

Lire les commandes une à une et leurs sorties :

```bash
git --version
git rev-parse --show-toplevel
git status --short --branch
git diff --name-only
git diff --cached --name-only
git ls-files --error-unmatch README.md
```

Si la racine retournée est un dépôt parent inattendu, ou si l’index contient un autre travail, arrêter la préparation et choisir avec le formateur une copie isolée. Ne pas désindexer ni restaurer le travail d’autrui. Ne pas créer un dépôt imbriqué.

Un README non suivi n’apparaît pas dans le diff ordinaire. Conserver une référence avant modification. Si une référence Git ne peut pas être établie dans une copie isolée autorisée, utiliser la comparaison de fichiers dans VS Code et documenter cette limite.

## Cadrer la demande et conserver les réponses

Avec les prompts 22-A et 22-B repris dans `sources/S22/Prompts-S22.md`, demander une lecture sans modification puis un plan. Indiquer l’objectif du README, les sources disponibles, les fichiers protégés et la définition de fini. Conserver la demande exacte, la réponse initiale, les corrections demandées et la réponse retenue dans `06-workflows/prompt-et-reponse-S22.md`.

La mission du projet porte uniquement sur README.md. Le plan précise les rubriques à clarifier, les liens à contrôler et le lancement réellement disponible. Les fonctions et tests décrits doivent exister dans les fichiers lus. Si le plan propose une refonte du code, le faire corriger avant action.

## Produire et vérifier

Après l’accord sur le plan, appliquer une seule amélioration cohérente. Par exemple, expliquer comment lancer la copie et quelles ressources elle utilise. Ne pas transformer l’absence de test en une réussite supposée.

| Contrôle | Résultat attendu | Ce qu’il faut consigner |
| --- | --- | --- |
| Texte du README | Chaque fonction annoncée correspond au projet | Fichier consulté et passage vérifié |
| Liens relatifs | La cible attendue existe et s’ouvre | Destination et observation réelle |
| Lancement | La bonne copie est affichée par le mode prévu | Commande ou geste, adresse et résultat |
| Périmètre | Seul README.md a changé dans le projet | Diff de travail et liste des chemins |
| État après modification | Le geste témoin reste possible | Attendu, observé et statut |

Choisir RÉUSSI, ÉCHEC ou NON TESTÉ pour chaque contrôle. Si Codex est indisponible, poursuivre manuellement et indiquer NON EXÉCUTÉ AVEC CODEX. Si le projet ne peut pas être lancé, conserver la cause et la reprise prévue.

## Préparer le commit local

```bash
git diff -- README.md
git diff --cached
git status --short
```

Comparer ces sorties à l’état initial. Si l’index est vide et le changement conforme, sélectionner le chemin prévu puis relire **tout** l’index :

```bash
git add -- README.md
git diff --cached --name-only
git diff --cached
git diff --cached --check
```

Proposer le message ; le commit est exécuté seulement dans le cadre autorisé par le formateur. Après cet accord :

```bash
git commit -m "docs: clarifier le lancement du projet"
git log -1 --oneline
git show --stat --oneline HEAD
git status --short --branch
```

Le message reste à adapter au changement réel. Noter l’identifiant uniquement si le commit existe. Statut : RÉALISÉ, NON RÉALISÉ ou BLOQUÉ, avec cause et prochaine action. Un commit ne sauvegarde pas les fichiers ignorés et n’envoie rien sur GitHub.

## Remplir les cinq traces

1. `dossier-atelier-vscode-codex.md` : objectif, racine, état initial, périmètre et critères.
2. `prompt-et-reponse-S22.md` : demande, plan, réponses et correction.
3. `journal-decisions.md` : choix retenu, raison, conséquence et date réelle.
4. `rapport-apres-action-S22.md` : modifications, tests, Git, limites et suite.
5. `preuve-22-atelier-numerique.md` : références permettant au pilote de refaire le contrôle.

Le kit candidat garde ses dossiers `06-workflows/` et `07-portfolio/`. Il ne remplace ni le projet, ni les captures à produire depuis les manipulations réelles.

## Organisation du temps

| Minutes du socle | Action |
| --- | --- |
| 0–10 | Retrouver S21 et lire la racine ainsi que l’état initial |
| 10–25 | Lecture du projet, faits et hypothèses |
| 25–40 | Cadrage et plan retenu |
| 40–60 | Amélioration et contrôles |
| 60–75 | Diff complet, sélection et commit autorisé |
| 75–90 | Traces, preuve et relais S23 |

Les 30 minutes facultatives servent à corriger un écart ou à faire relire le README par un binôme. Si la reprise intervient après la séance, conserver les dates réelles ; ne pas antidater la preuve au 7 décembre.

Pour entrer dans S23, savoir expliquer la modification, son contrôle et le statut Git réel. Une partie incomplète reste signalée ; elle n’oblige pas à inventer une preuve de réussite.
