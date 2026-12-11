# Le lecteur numérique

Une maquette de lecture du projet **Le Cercle des Diamants — Histoire, transmission et engagement humain**, par Abderrahman EL HISSE, Atelier LN-IA.

Statut : **PROPOSITION**, version du 10 décembre 2026. Aucune validation éditoriale ou autorisation de publication n’est présumée.

## Démarrage

Sous Windows, double-cliquer sur `VISUALISER-LE-LIVRE.cmd` dans le dossier parent. Le lanceur fonctionne depuis n’importe quel répertoire de départ, vérifie Node.js et npm, installe les dépendances manquantes avec `npm ci`, puis demande à Vite d’ouvrir le navigateur. L’installation initiale nécessite Internet. Le serveur écoute uniquement sur `127.0.0.1`. Garder la fenêtre ouverte et utiliser `Ctrl+C` pour arrêter la lecture locale. Le mode `VISUALISER-LE-LIVRE.cmd --check` contrôle les prérequis sans installation, ouverture du navigateur ni démarrage du serveur.

Node.js 24 LTS et npm sont requis. Dans ce dossier :

```powershell
npm.cmd ci
npm.cmd run dev
```

Suivre l’adresse locale affichée. Sur les autres systèmes, remplacer `npm.cmd` par `npm`.

```powershell
npm.cmd test
npm.cmd run build
npm.cmd run preview
```

`build` vérifie TypeScript puis compile le site dans `dist/`. `preview` sert cette compilation localement. Ce serveur de prévisualisation n’est pas un hébergement de production. Les chemins relatifs des ressources permettent une installation dans un sous-dossier d’un hébergement statique.

## Publication GitHub Pages

Le workflow `.github/workflows/pages.yml`, à la racine du dépôt, publie uniquement `mini-site/dist/` après `npm ci`, `npm test` et `npm run build`. Il est déclenché par un push sur `main` ou depuis GitHub Actions. Le dépôt entier est lu pour compiler les imports du manuscrit et de la couverture ; seul le site compilé est envoyé dans l’artefact de publication.

GitHub Pages utilise la source **GitHub Actions**. L’adresse prévue est https://elhisse-clprepas.github.io/atelier-cercle-des-diamants/.

Le script `scripts/ecrire-deploiement.mjs` est exécuté après la compilation dans le workflow. Il crée `dist/deploiement.json` avec l’identifiant du commit et du run. Il peut aussi être exécuté localement après `build` pour identifier une compilation de contrôle. La publication ne modifie pas le statut éditorial de la maquette.

Les versions effectivement installées sont conservées dans `package-lock.json`. Utiliser `npm ci` pour les réinstaller à l’identique.

## Contenu et cohérence

Les fichiers `03_MANUSCRIT/INTRODUCTION.md` et `03_MANUSCRIT/CH01_PILOTE.md` sont importés à la compilation. Aucune copie éditoriale séparée n’est entretenue. Le lecteur découpe le texte par section et par groupes de paragraphes, sans les réécrire. Il conserve le dossier éditorial associé au chapitre, les références de travail et les tableaux. Les pages longues se lisent avec un défilement vertical ; agrandir les caractères ne masque pas le reste du texte.

Les folios du lecteur sont des repères de navigation. Les citations `[S001, p. …]` désignent toujours les pages physiques de la source, et non ces folios. Les originaux ne sont pas inclus dans l’application.

La couverture provient de `05_EDITION/Couverture-Cercle-Des-Diamants-LN-IA.png`. Voir `05_EDITION/CHOIX-COUVERTURE.md` pour sa provenance. Elle est une création originale assistée par IA. Sa réutilisation dans cette maquette ne confère pas de droit de reproduction à un tiers.

L’ouverture et la page de clôture sont des propositions de présentation. Elles n’ajoutent aucun fait historique sur l’association. Les autres chapitres sont signalés comme restant à rédiger.

## Navigation et accessibilité

- Boutons précédent/suivant bornés à une page et curseur à pas entier.
- Sommaire dans un dialogue natif, refermable avec Échap ; retour au texte après sélection.
- Touches gauche/droite, Début et Fin ; les champs de saisie conservent leurs commandes natives.
- Balayage horizontal d’au moins 60 pixels, avec discrimination du geste vertical et annulation des gestes interrompus.
- Adresse de page par fragment, historique précédent/suivant du navigateur et reprise locale de lecture.
- Taille du texte réglable de 17 à 25 pixels ; les réglages restent facultatifs si le stockage est bloqué.
- Transitions de 360 ms, annulées proprement en cas de navigation rapide ; absence d’animation si la préférence système le demande.
- Liens d’évitement, libellés accessibles, position annoncée et focus visible.

La pagination est stable tant que le manuscrit et les règles de découpage ne changent pas. Une modification du texte peut déplacer les pages : les fragments ne constituent pas des identifiants bibliographiques permanents.

## Vérification

Les tests vérifient que chaque paragraphe des deux manuscrits est conservé dans l’ordre, que les identifiants sont uniques, que les bornes de navigation sont respectées, que le HTML brut est échappé et que les tableaux conservent leurs cellules.

La vérification visuelle et les gestes tactiles sur appareil réel restent à effectuer : l’accès au navigateur de prévisualisation était indisponible pendant cette session. La compilation et les tests automatisés ne remplacent pas ce contrôle.

## Références techniques consultées

- [Vite — Building for Production](https://vite.dev/guide/build.html), consulté le 10 décembre 2026 : compilation et chemins relatifs.
- [Vite — Deploying a Static Site](https://vite.dev/guide/static-deploy.html), consulté le 10 décembre 2026 : distinction compilation, prévisualisation et hébergement.

Ces références concernent l’outil de production et ne sont pas des sources documentaires du livre.
