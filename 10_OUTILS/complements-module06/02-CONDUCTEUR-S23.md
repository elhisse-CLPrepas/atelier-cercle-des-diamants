# Conduire S23 — approfondir Git et GitHub

Vendredi 11 décembre 2026 · 19 h 00 · Heure de Marrakech

Socle : 90 minutes ; approfondissement facultatif : 30 minutes. L’horaire est repris du README, de la fiche et du conducteur de l’atelier S23 fourni. Ce complément est une PROPOSITION À RELIRE.

## Préparer la séance

Ouvrir le parcours commun, le présent dossier et le guide de lecture numérique des workflows. Préparer le README et le statut du dépôt S22, ou annoncer le recours à la démonstration fictive si la copie manque. Ne pas confondre le dépôt des supports et le projet du candidat.

Les sources `sources/S23/` conservent la fiche, les prompts 23-A à 23-E, la checklist, le conducteur et le journal de la démonstration fournie. Ce journal décrit une exécution antérieure du cas fictif ; il n’est pas régénéré par cette livraison et son commit ne doit pas être utilisé comme identifiant candidat.

Le socle se termine localement. Le scénario distant sert à comprendre le workflow, sans exécuter de push, de PR, de fusion, de release ou de publication pendant ce parcours. Une action distante ultérieure exige un mandat correspondant au dépôt, à la branche et à l’audience concernés.

## Déroulé de 90 minutes

| Temps | Conduite du formateur | Production du participant |
| --- | --- | --- |
| 0–10 | Reprendre S22, montrer les cinq traces et le statut du commit | Besoin restant ou résultat S22 situé |
| 10–20 | Faire distinguer disque, index, commit, distant et site publié | Explication des cinq espaces avec un exemple |
| 20–30 | Lire les exclusions et le périmètre du changement | Racine, fichiers permis et éléments à préserver |
| 30–45 | Lire statut, historique et deux diffs dans le dépôt repris | Observations datées, sans modification d’un index étranger |
| 45–60 | Lire l’algorithme et cadrer une amélioration documentaire | Attendu, fichier autorisé et contrôle proposé |
| 60–80 | Observer ou exécuter le cycle local autorisé, puis vérifier le commit | Contexte explicite, résultats réels et identifiant s’il existe |
| 80–90 | Préparer preuve 23 et action S24 | Trois pièces complétées ou limites documentées |

## Questions à poser dans le socle

- Où se trouve la racine du dépôt et quelle est la branche réelle ?
- Quelles différences montre `git diff` ? Que montre `git diff --cached` ?
- Quel chemin est sélectionné et quels autres changements restent hors de l’index ?
- Le fichier ignoré est-il déjà suivi ? Pourquoi `.gitignore` ne purge-t-il pas un historique ?
- Quel contrôle permet de dire que le README est fidèle ?
- L’identifiant montré vient-il de votre manipulation ou de la démonstration ?
- Un commit local suffit-il à publier le site ? Quelle décision manque encore ?

L’animateur peut montrer les commandes de lecture :

```bash
git rev-parse --show-toplevel
git branch --show-current
git status --short --branch
git log --oneline --decorate -n 5
git diff -- README.md
git diff --cached --name-only
git diff --cached
git ls-files -- README.md
```

`git check-ignore -v -- chemin-a-examiner` se lit après remplacement du chemin par une cible réelle. Ne pas présenter cette chaîne d’exemple comme une commande déjà exécutée. Toute valeur sensible reste hors de la projection et des captures.

## Approfondissement de 30 minutes : comprendre la collaboration

| Minutes | Lecture guidée | Trace attendue |
| --- | --- | --- |
| 90–100 | Besoin, issue, branche et contrôle local | Tâche et critères de fin |
| 100–110 | Push, pull request et revue | Acteurs, branche, diff à relire et décision nécessaire |
| 110–120 | Fusion, release, documentation et Pages | Distinction entre version du code, version livrée et site mis en ligne |

S’appuyer sur les chapitres du guide des workflows et sur l’algorithme fourni. Préparer les choix sans ouvrir de dépôt ni modifier de droits. Une branche est une ligne de travail ; une PR propose une intégration ; une revue examine les différences. Une release permet d’identifier une livraison. GitHub Pages relève d’un déploiement distinct et n’est pas une conséquence automatique de chaque commit.

## Sortie et relecture

Le participant remet `06-workflows/initiation-git-github.md`, `07-portfolio/preuve-23-git-github.md` et `06-workflows/plan-workflow-S24.md`. Il choisit un contexte : démonstration observée, essai local exécuté ou scénario préparé. Les parties non exécutées restent NON EXÉCUTÉ ou NON TESTÉ selon le contrôle concerné.

Le pilote peut retenir À REPRENDRE, EN PROGRESSION ou PRÊT POUR VALIDATION HUMAINE. Seul le pilote attribue une validation ; la page de suivi et les exports ne le font pas.

S24 reste fixée au lundi 14 décembre. Préparer une amélioration courte et son attendu, sans commencer automatiquement une mise en ligne. Le participant doit pouvoir expliquer comment il passera du besoin au résultat vérifié.
