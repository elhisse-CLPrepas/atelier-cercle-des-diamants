# Déploiement du lecteur — préparation du 11 décembre 2026

Instruction explicite : pousser le dossier de travail et le déployer sur GitHub, après vérification de l’existence du dépôt distant.

## État distant consulté

Le dépôt public `elhisse-CLPrepas/atelier-cercle-des-diamants` existe. Sa branche principale est `main`. `git ls-remote` a retourné le commit `3968f29d6c35a3be3fbf41d2f58b10d6bfd8bd48`, ancêtre des deux commits locaux en attente. L’API Pages a répondu HTTP 404 avant configuration : aucun site Pages n’était configuré à ce stade.

## Préparation technique

Ajout de `.github/workflows/pages.yml` : Node.js 24, installation npm verrouillée, tests du lecteur, compilation TypeScript/Vite, marqueur de commit, artefact limité à `mini-site/dist/`, puis déploiement Pages. Les actions sont épinglées aux révisions indiquées par la documentation officielle Vite consultée. Les permissions d’écriture Pages et de jeton d’identité sont limitées au job de déploiement.

La base relative Vite `./` est conservée. Les deux manuscrits et la couverture importés par le lecteur sont présents dans les fichiers Git suivis. Les sources originales et les données privées restent exclues. Les rapports et scripts d’atelier sont présents dans le dépôt public selon le périmètre Git, mais ne font pas partie du site compilé.

Le script `mini-site/scripts/ecrire-deploiement.mjs` crée un marqueur `deploiement.json` dans la sortie compilée. Son commit permettra de vérifier la version servie après déploiement.

## Sources techniques consultées

- [Vite — Deploying a Static Site](https://vite.dev/guide/static-deploy.html), consulté le 11 décembre 2026 : workflow GitHub Pages et révisions des actions.
- [GitHub — REST API endpoints for GitHub Pages](https://docs.github.com/en/rest/pages/pages), consulté le 11 décembre 2026 : création du site en mode `workflow`.

Ces références concernent la production du lecteur et ne sont pas des sources historiques du livre. Le résultat effectif des commandes, le commit publié et les contrôles HTTP seront consignés dans le compte rendu de livraison. Statut de la préparation : DOCUMENTE ; textes du lecteur : PROPOSITION, sans validation d’auteur nouvelle.
