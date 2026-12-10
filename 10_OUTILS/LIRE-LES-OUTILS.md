# Produire une nouvelle version Word

Les documents Word et PDF déjà livrés s’ouvrent directement. Aucun outil de programmation n’est nécessaire pour les lire ou les modifier dans Word.

Pour reconstruire le manuscrit depuis les fichiers Markdown, ouvrir un terminal dans le dossier du pack et installer la dépendance si elle manque :

```bash
python -m pip install -r 10_OUTILS/requirements.txt
python 10_OUTILS/construire_livre.py
```

Le script lit INTRODUCTION.md et CH01_PILOTE.md dans 03_MANUSCRIT. Il ajoute ensuite les fichiers nommés CH02_TEXTE.md, CH03_TEXTE.md et ainsi de suite. Le modèle de chapitre reste dans 08_ATELIER_AGENTS et n’est pas ajouté automatiquement.

Une nouvelle exécution conserve le Word précédent en créant un nom horodaté. Le script ne contacte aucun service en ligne. Les missions des agents sont lancées séparément à l’aide du prompt maître.

Après reconstruction, ouvrir le Word, relire la mise en page puis exporter en PDF depuis Word ou votre outil habituel. Le script ne génère pas de PDF automatiquement sur votre ordinateur.

Les tableaux CSV utilisent l’encodage UTF-8 avec BOM et le séparateur point-virgule. Ils sont destinés à être ouverts dans Excel ou un éditeur de données.

Le fichier INVENTAIRE-FICHIERS.csv répertorie les fichiers du pack. MANIFEST-SHA256.txt permet de contrôler leur intégrité. Ces deux fichiers décrivent l’état livré et ne sont pas actualisés par le script de manuscrit.
