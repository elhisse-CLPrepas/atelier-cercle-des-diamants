# Reprendre le projet dans VS Code et Codex

## Première ouverture

1. Téléchargez puis décompressez le pack dans un dossier de travail. Conservez le ZIP d’origine.
2. Dans VS Code, ouvrez le dossier qui contient AGENTS.md et PROMPT-MAITRE.md. Ouvrir le dossier complet donne à l’agent les repères du projet.
3. Lisez le document de démarrage du pack, le sommaire et le chapitre pilote.
4. Ouvrez votre outil Codex déjà configuré. Collez la mission du fichier PROMPT-MAITRE.md.
5. Demandez un premier résultat limité : reprendre le chapitre pilote avec ses sources et sa fiche de validation.

Le pack n’exige pas de service payant supplémentaire pour être lu ou modifié. Le fonctionnement de votre outil d’agent dépend de l’environnement et de l’accès que vous utilisez déjà.

## Trois commandes de travail en langage naturel

### Documenter une section

« Consulte S001 aux pages indiquées par le sommaire. Prépare une fiche des faits utiles au chapitre choisi. Sépare les faits documentés, les interprétations et les questions d’entretien. Donne les références de pages physiques. Enregistre la fiche dans 02_RECHERCHE. »

### Rédiger une version à relire

« Lis la fiche de faits et le chapitre existant. Rédige une version continue dans 03_MANUSCRIT. Conserve le titre et l’angle validés. N’ajoute aucun témoignage inventé. Place les demandes de confirmation dans une fiche distincte de 04_VALIDATION. »

### Préparer la relecture

« Compare le chapitre avec ses sources. Contrôle les noms, dates, chiffres et citations. Corrige les erreurs démontrables. Présente les divergences non résolues avec leurs deux sources. Mets à jour le suivi et le journal de session. »

## Une séance de 60 minutes

| Durée indicative | Action | Résultat |
|---|---|---|
| 10 min | Lire les sources et choisir la question du chapitre | Périmètre clair |
| 25 min | Faire produire une section par l’agent | Texte référencé |
| 15 min | Relire les faits et le style | Corrections visibles |
| 10 min | Sauvegarder et consigner la reprise | Prochaine action définie |

Ces durées servent à organiser une séance. Elles ne prédisent pas la durée totale du livre.

## Versionner sans perdre le travail

Utilisez des versions de travail explicites, par exemple `C01_v0.2_2026-12-09.md`. Avant une révision importante, conservez la version précédente. Dans un projet déjà suivi par Git, relisez les différences avant de les enregistrer selon votre pratique habituelle. N’envoyez pas le dossier 07_PRIVE vers un dépôt public.

En fin de séance, ajoutez au journal : date, tâche, fichiers modifiés, sources nouvelles, décisions et prochaine action. Les durées réelles vont dans JOURNAL-TEMPS.csv.

## Premier jalon proposé

L’objectif du prochain cycle est un chapitre pilote que l’auteur peut accepter ou corriger. Une fois son ton et sa structure retenus, ils servent de référence aux autres chapitres. La collecte d’archives et d’entretiens continue en parallèle.

## Deux ensembles à conserver

Le dossier de travail contient les sources, les contacts, les brouillons et les retours. Le dossier de diffusion contient seulement les fichiers sélectionnés pour les lecteurs. L’agent éditeur prépare cette sélection à partir de la version acceptée.
