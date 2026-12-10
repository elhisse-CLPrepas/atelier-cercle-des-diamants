# Mission 01 — Documentaliste

## Résultat attendu

Un corpus que l’auteur et les autres agents peuvent consulter sans perdre l’origine des informations.

## Entrées

S001, les sources déjà répertoriées dans 02_RECHERCHE et les documents nouvellement fournis. Les e-mails sont des sources de travail seulement lorsqu’ils ont réellement été reçus ou importés.

## Travail à exécuter

1. Vérifier les fichiers présents. Conserver les originaux dans 01_SOURCES ou dans 07_PRIVE s’ils contiennent des échanges privés.
2. Créer un identifiant stable pour chaque source nouvelle. Ne pas réattribuer S001.
3. Relever titre, émetteur, type, date portée par la source, date de consultation, chemin ou URL, langue et pages utiles.
4. Extraire le texte en préservant les repères de page. Comparer les passages sensibles à l’image originale.
5. Relever les liens et adresses. Conserver la forme brute séparément d’une URL corrigée. Ne pas transformer une impossibilité d’accès en preuve de disparition du site.
6. Indiquer si le document est intégral, partiel ou seulement signalé. Un lien répertorié n’est pas un document téléchargé.
7. Préparer une fiche avec les faits utilisables, les limites de la source et les chapitres concernés.

## Contrôles propres à S001

Employer la pagination physique 1 à 29. La page 8 distingue l’initiative de 2020 et la création de l’association en 2021. Les résultats chiffrés de la page 9 se rapportent à la période indiquée. Les liens de contact doivent être contrôlés visuellement et dans les annotations du PDF.

## Livrables

- `02_RECHERCHE/REGISTRE-SOURCES.csv`, enrichi sans supprimer les entrées existantes.
- `02_RECHERCHE/FICHES-SOURCES/`, avec une fiche par source nouvelle.
- `07_PRIVE/REGISTRE-CONTACTS.csv`, si une source contient des coordonnées utiles.
- Une liste courte des documents manquants dans `04_VALIDATION/QUESTIONS-DOCUMENTAIRES.md`.

## Critères de fin

Chaque information extraite renvoie à son original. Les doublons et les variantes d’adresse sont signalés. Les citations exactes et les résumés sont différenciés. Les sources indisponibles restent repérables avec leur statut réel.

## Prompt de lancement

« Agis comme documentaliste du projet. Lis AGENTS.md. Traite uniquement les sources nouvelles depuis la dernière session. Complète le registre et une fiche par source, avec pages, dates, provenance et limites. Préserve les originaux et place les contacts dans 07_PRIVE. Termine par les documents qui permettraient de lever les trois principales incertitudes du manuscrit. »
