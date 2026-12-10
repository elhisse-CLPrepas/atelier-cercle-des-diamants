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

Prochaine action éditoriale proposée : préparer la fiche autonome de vérification du chapitre 1, puis une version datée à relire. Aucune validation d'auteur n'est présumée.
