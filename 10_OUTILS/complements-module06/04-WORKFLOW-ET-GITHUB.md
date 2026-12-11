# Comprendre le workflow du local à la collaboration

Complément S22–S23 · PROPOSITION À RELIRE · 11 décembre 2026

## Les cinq espaces à distinguer

| Espace | Geste ou outil | Trace à examiner |
| --- | --- | --- |
| Disque | Enregistrer une modification dans l’éditeur | Fichier lu et différence de travail |
| Index | Sélectionner un chemin avec git add | Diff indexé complet |
| Historique local | Créer un commit autorisé | Identifiant, message et contenu du commit |
| Dépôt distant | Envoyer des commits par un push autorisé | Branche et commit présents sur le dépôt cible |
| Site publié | Déployer une compilation selon le projet | Adresse et version effectivement servies |

Un fichier enregistré n’est pas nécessairement indexé. Un fichier indexé n’est pas encore un commit. Un commit local n’est pas encore envoyé. Un dépôt de code accessible n’est pas nécessairement un site utilisable.

## Le cycle de travail

1. **Comprendre le besoin.** Décrire la difficulté et l’utilisateur concerné, sans proposer immédiatement une refonte.
2. **Cadrer.** Définir les chemins autorisés, les protections, l’attendu et le contrôle. Une issue peut porter ce cadrage dans un travail collaboratif.
3. **Préparer la ligne de travail.** Identifier le dépôt et la branche ; une nouvelle branche n’est créée que si le scénario le prévoit.
4. **Produire et tester.** Modifier dans le périmètre, comparer attendu et observé, corriger les écarts.
5. **Enregistrer.** Sélectionner les chemins prévus, relire tout l’index, puis contrôler le commit effectivement créé.
6. **Proposer au collectif.** Dans un mandat distant distinct, préparer le push et la pull request. Décrire le changement, sa justification et ses contrôles.
7. **Relire et intégrer.** Examiner le diff et les tests, demander les corrections utiles, puis décider de la fusion selon les règles du projet.
8. **Livrer et documenter.** Mettre à jour la documentation ; préparer une release ou un déploiement lorsque cela répond au besoin.

En S23, les étapes distantes restent un scénario. Les tests réels du participant et les tests décrits dans le journal du cas fictif sont consignés séparément.

## Une proposition de changement compréhensible

Voici une trame à préparer, sans la publier :

```text
Problème : le README ne précise pas comment ouvrir la copie.
Changement proposé : clarifier la rubrique Lancement de README.md.
Périmètre : README.md uniquement ; pas de changement du code.
Contrôle prévu : ouvrir la bonne copie et vérifier les liens relatifs.
Résultat réellement observé : à renseigner après le test.
État du commit : à renseigner selon l’exécution réelle.
Décision distante : non demandée dans le socle de cette séance.
Limite : aucune preuve de mise en ligne n’est produite par ce scénario.
```

Cette trame sert à formuler un travail ; elle ne constitue pas une issue ou une PR réellement ouverte.

## Lire du code public sur GitHub

Un dépôt public permet d’étudier des fichiers source, une documentation, un historique et parfois les échanges autour des propositions de changement. Commencer par le README, la licence, les consignes de contribution et les tests disponibles. Les usages de copie et de redistribution dépendent notamment de la licence ; la simple visibilité du code ne fournit pas toutes les autorisations.

Pour l’atelier, choisir un petit exemple dont le périmètre est compris. Préparer une question de lecture ou une amélioration documentaire. Ne pas envoyer une contribution à un tiers au titre de ce support.

## Préparer le distant sans le modifier

Dans le scénario, préciser le dépôt visé, la branche, la visibilité, les accès et les fichiers autorisés. Relire le contenu et l’historique à partager. Une configuration `.gitignore` ne retire pas un secret déjà enregistré. Si un élément sensible est découvert, arrêter le partage et faire traiter le cas avec le responsable du dépôt ; ne pas improviser une réécriture d’historique.

Un refus d’authentification, une branche distante différente ou un conflit n’appelle pas un push forcé. Relever l’erreur sans valeur sensible et demander un diagnostic adapté. L’atelier n’utilise ni suppression distante, ni reset destructif, ni nettoyage forcé.

## Relais S24

Choisir une seule amélioration courte, une entrée identifiable, un résultat attendu et une preuve à conserver. S24 permettra d’utiliser le workflow et de rendre le README transmissible. La décision de publier un site reste distincte de la décision d’enregistrer le code.
