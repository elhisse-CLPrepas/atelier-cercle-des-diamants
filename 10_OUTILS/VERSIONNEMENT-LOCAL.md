# Versionnement local

Mise en place : 10 décembre 2026. Statut : DOCUMENTE pour les opérations Git locales ; PROPOSITION pour la suite éditoriale.

Le dépôt suit les textes de travail, registres, scripts et couvertures. Le fichier `.gitignore` exclut notamment `07_PRIVE/`, `01_SOURCES/`, les exports Word/PDF de pilotage et d'édition, les rendus de contrôle et les profils temporaires LibreOffice. Ces fichiers restent présents sur le disque. Git ne constitue donc pas une sauvegarde complète du projet : conserver séparément une copie des sources, documents privés et exports.

Commandes usuelles depuis la racine du projet :

```powershell
git status --short --branch
git diff
git add -- chemin/du/fichier
git diff --cached --stat
git diff --cached
git commit -m "Décrire la modification"
git log --oneline -5
```

Avant chaque commit, contrôler les fichiers ajoutés et les différences. Le dépôt distant `origin` est configuré vers https://github.com/elhisse-CLPrepas/atelier-cercle-des-diamants.git à la demande de l’auteur. Pour envoyer les prochains commits après contrôle, utiliser `git push origin main`.

Le manifeste SHA256 et l'inventaire existants restent des instantanés historiques ; ils ne sont pas régénérés à chaque commit. L'historique Git décrit les changements ultérieurs des fichiers suivis.

## Périmètre complété le 11 décembre 2026

Le lecteur Vite est suivi avec son code, ses tests, sa configuration et son verrou npm. `node_modules/` et `mini-site/dist/` restent exclus. Le lanceur Windows fait partie des sources suivies.

Les scripts d’intégration et de contrôle du Module 06, leurs contenus de production, les manifestes et les rapports sont conservés dans l’historique de cet atelier. Les sous-dossiers `04_VALIDATION/**/livraison/` sont des copies générées, exclues sans suppression. Les manifestes voisins décrivent les empreintes constatées à leur date ; ils ne constituent pas une copie complète des livraisons.

Plusieurs scripts utilisent les chemins des dossiers d’ateliers indiqués par l’auteur. Une copie du dépôt sur un autre poste ne fournit pas ces sources externes. Relire les chemins et les instructions avant de lancer une génération ou une installation ; les opérations d’installation ne font pas partie des contrôles Git.

Le versionnement local de cette séance n’envoie aucun commit sur `origin`. Les publications du Module 06 consignées dans le journal concernent son dépôt distinct.

## Publication du lecteur sur GitHub Pages

À la demande explicite de l’auteur, le workflow `.github/workflows/pages.yml` prépare la publication du lecteur sur https://elhisse-clprepas.github.io/atelier-cercle-des-diamants/. Un push sur `main` déclenche les tests et la compilation, puis le déploiement du seul dossier `mini-site/dist/`. Cette configuration remplace le fonctionnement sans déploiement des premières séances.

Avant un prochain push, relire les changements et lancer les contrôles du lecteur. Après publication, comparer le commit du fichier public `deploiement.json` à celui attendu et vérifier l’accueil ainsi que les ressources compilées. Un échec technique ou une publication ne constitue pas une décision de validation éditoriale.

Prochaine action éditoriale proposée : préparer la fiche autonome de vérification du chapitre 1, puis une version datée à relire. Aucune validation d'auteur n'est présumée.
